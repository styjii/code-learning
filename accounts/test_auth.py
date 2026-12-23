"""Inscription, réinitialisation du mot de passe, sessions et isolation des projets entre comptes."""

import io
import re
import zipfile

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from editor.models import EditorPreferences, Project

User = get_user_model()
PASSWORD = "Un-mot-de-passe-solide-42"
NEW_PASSWORD = "Un-autre-secret-tres-long-77"


class CacheMixin:
    def setUp(self):
        cache.clear()
        self.addCleanup(cache.clear)


class RegistrationTests(CacheMixin, TestCase):
    def register(self, client=None, **extra):
        data = {"username": "alice", "email": "alice@example.com", "password1": PASSWORD, "password2": PASSWORD}
        return (client or self.client).post(reverse("register"), {**data, **extra})

    def test_page_is_public_and_linked_from_login(self):
        self.assertEqual(self.client.get(reverse("register")).status_code, 200)
        response = self.client.get(reverse("login"))
        self.assertContains(response, reverse("register"))
        self.assertContains(response, reverse("password_reset"))

    def test_creates_an_ordinary_account_and_logs_in(self):
        response = self.register(is_staff="on", is_superuser="on")
        self.assertRedirects(response, reverse("index"), fetch_redirect_response=False)
        user = User.objects.get(username="alice")
        self.assertFalse(user.is_staff or user.is_superuser)
        self.assertNotEqual(user.password, PASSWORD)
        self.assertEqual(self.client.session["_auth_user_id"], str(user.pk))

    def test_invalid_data_creates_nothing(self):
        User.objects.create_user("bob", "bob@example.com", PASSWORD)
        cases = {
            "identifiant pris (casse)": {"username": "BOB"},
            "e-mail pris (casse)": {"email": "BOB@example.com"},
            "e-mail absent": {"email": ""},
            "mot de passe faible": {"password1": "123", "password2": "123"},
            "confirmation différente": {"password2": NEW_PASSWORD},
        }
        for label, data in cases.items():
            with self.subTest(label):
                self.assertEqual(self.register(**data).status_code, 200)
                self.assertEqual(User.objects.count(), 1)
                self.assertNotIn("_auth_user_id", self.client.session)

    def test_next_stays_on_this_site(self):
        response = self.register(next="https://evil.example/")
        self.assertEqual(response["Location"], reverse("index"))

    def test_local_next_is_followed(self):
        response = self.register(next="/editor/codelab-py/")
        self.assertEqual(response["Location"], "/editor/codelab-py/")

    def test_csrf_is_required(self):
        self.assertEqual(self.register(Client(enforce_csrf_checks=True)).status_code, 403)

    @override_settings(REGISTRATION_OPEN=False)
    def test_can_be_closed(self):
        self.assertEqual(self.register().status_code, 404)
        self.assertNotContains(self.client.get(reverse("login")), "/accounts/register/")
        self.assertFalse(User.objects.exists())

    @override_settings(REGISTER_MAX_ACCOUNTS_PER_IP=1)
    def test_accounts_per_ip_are_capped(self):
        self.register()
        response = self.register(Client(), username="bob", email="bob@example.com")
        self.assertEqual(response.status_code, 429)
        self.assertEqual(User.objects.count(), 1)

    @override_settings(REGISTER_MAX_ATTEMPTS_PER_IP=1)
    def test_attempts_per_ip_are_capped(self):
        self.register(password2="x")
        self.assertEqual(self.register().status_code, 429)


class PasswordResetTests(CacheMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.user = User.objects.create_user("alice", "alice@example.com", PASSWORD)
        self.project = Project.objects.create(owner=self.user, name="garde", data={"html": "<p>x</p>"})

    def ask(self, email="alice@example.com"):
        return self.client.post(reverse("password_reset"), {"email": email})

    def link(self):
        return re.search(r"https?://[^/\s]+(/accounts/reset/\S+)", mail.outbox[-1].body).group(1)

    def test_full_flow(self):
        other_session = Client()
        other_session.force_login(self.user)

        self.assertRedirects(self.ask(), reverse("password_reset_done"))
        link = self.link()
        form_url = self.client.get(link)["Location"]
        self.assertContains(self.client.get(form_url), "new_password1")
        response = self.client.post(form_url, {"new_password1": NEW_PASSWORD, "new_password2": NEW_PASSWORD})
        self.assertRedirects(response, reverse("password_reset_complete"))

        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password(NEW_PASSWORD))
        self.assertEqual(other_session.get("/editor/codelab-js/").status_code, 302)  # anciennes sessions fermées
        self.assertContains(Client().get(link), "Ce lien a expiré")                 # lien à usage unique
        self.assertTrue(Project.objects.filter(pk=self.project.pk, owner=self.user).exists())

    def test_unknown_address_gets_the_same_answer(self):
        self.assertRedirects(self.ask("inconnu@example.com"), reverse("password_reset_done"))
        self.assertEqual(mail.outbox, [])

    @override_settings(RESET_MAX_PER_EMAIL=2)
    def test_mails_per_address_are_capped_silently(self):
        for _ in range(4):
            self.assertRedirects(self.ask(), reverse("password_reset_done"))
        self.assertEqual(len(mail.outbox), 2)

    @override_settings(RESET_MAX_PER_IP=1)
    def test_requests_per_ip_are_capped(self):
        self.ask()
        self.assertEqual(self.ask().status_code, 429)

    @override_settings(SITE_URL="https://cours.example.com", ALLOWED_HOSTS=["testserver", "autre.example"])
    def test_link_uses_the_canonical_address(self):
        self.client.post(reverse("password_reset"), {"email": "alice@example.com"}, HTTP_HOST="autre.example")
        self.assertIn("https://cours.example.com/accounts/reset/", mail.outbox[0].body)

    def test_weak_new_password_is_refused(self):
        self.ask()
        form_url = self.client.get(self.link())["Location"]
        response = self.client.post(form_url, {"new_password1": "123", "new_password2": "123"})
        self.assertEqual(response.status_code, 200)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password(PASSWORD))


class ProjectIsolationTests(CacheMixin, TestCase):
    """Deux comptes : Bob ne doit ni voir, ni modifier, ni supprimer, ni exporter les projets d'Alice."""

    CONTENT = {
        "codelab-js": {"html": "secret", "css": "", "js": ""},
        "codelab-ts": {"html": "secret", "css": "", "ts": ""},
        "codelab-py": {"files": [{"name": "main.py", "content": "secret"}]},
    }

    def setUp(self):
        super().setUp()
        self.alice = User.objects.create_user("alice", "alice@example.com", PASSWORD)
        self.bob = User.objects.create_user("bob", "bob@example.com", PASSWORD)
        self.projects = {editor: Project.objects.create(owner=self.alice, editor=editor, name="secret", data=data)
                         for editor, data in self.CONTENT.items()}

    def urls(self, editor, pk):
        return (reverse("project-list", args=[editor]), reverse("project-detail", args=[editor, pk]),
                reverse("project-export-zip", args=[editor, pk]))

    def test_other_user_gets_404_everywhere(self):
        self.client.force_login(self.bob)
        for editor, project in self.projects.items():
            listing, detail, export = self.urls(editor, project.pk)
            with self.subTest(editor):
                self.assertEqual(self.client.get(listing).json(), [])
                self.assertEqual(self.client.get(detail).status_code, 404)
                self.assertEqual(self.client.get(export).status_code, 404)
                for method in (self.client.put, self.client.patch):
                    response = method(detail, {"name": "vole"}, content_type="application/json")
                    self.assertEqual(response.status_code, 404)
                self.assertEqual(self.client.delete(detail).status_code, 404)
                project.refresh_from_db()
                self.assertEqual((project.name, project.owner), ("secret", self.alice))

    def test_owner_cannot_be_forged(self):
        self.client.force_login(self.bob)
        response = self.client.post(
            reverse("project-list", args=["codelab-js"]),
            {"name": "injecte", "owner": self.alice.pk, "html": "", "css": "", "js": ""},
            content_type="application/json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Project.objects.get(pk=response.json()["id"]).owner, self.bob)

    def test_import_overwrite_never_reaches_another_account(self):
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, "w") as handle:
            handle.writestr("index.html", "bob")
        self.client.force_login(self.bob)
        response = self.client.post(
            reverse("project-import-zip", args=["codelab-js"]),
            {"zip_file": SimpleUploadedFile("secret.zip", archive.getvalue()), "on_conflict": "overwrite"})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Project.objects.get(pk=self.projects["codelab-js"].pk).data["html"], "secret")

    def test_anonymous_is_refused(self):
        for editor, project in self.projects.items():
            for url in self.urls(editor, project.pk):
                with self.subTest(url=url):
                    self.assertEqual(self.client.get(url).status_code, 401)
                    self.assertEqual(self.client.delete(url).status_code, 401)
        self.assertEqual(Project.objects.count(), 3)

    def test_writes_require_csrf(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.alice)
        project = self.projects["codelab-js"]
        self.assertEqual(client.delete(reverse("project-detail", args=["codelab-js", project.pk])).status_code, 403)

    def test_orphan_project_is_invisible(self):
        orphan = Project.objects.create(owner=None, name="orphelin")
        self.client.force_login(self.alice)
        detail = reverse("project-detail", args=["codelab-js", orphan.pk])
        self.assertEqual(self.client.get(detail).status_code, 404)

    def test_projects_and_preferences_survive_logout_and_login(self):
        EditorPreferences.objects.create(user=self.alice, monaco={"tabSize": 2})
        credentials = {"username": "alice", "password": PASSWORD}
        url = reverse("project-list", args=["codelab-py"])
        self.client.post(reverse("login"), credentials)
        before = self.client.get(url).json()
        self.client.post(reverse("logout"))
        self.assertEqual(self.client.get(url).status_code, 401)
        self.client.post(reverse("login"), credentials)
        self.assertEqual(self.client.get(url).json(), before)
        self.assertEqual(EditorPreferences.objects.get(user=self.alice).monaco, {"tabSize": 2})

    def test_preview_is_private_and_dropped_at_logout(self):
        self.client.force_login(self.alice)
        url = self.client.post(reverse("live-preview"), {"html": "secret"}).json()["url"]
        bob = Client()
        bob.force_login(self.bob)
        self.assertEqual(bob.get(url).status_code, 404)
        self.client.post(reverse("logout"))
        self.client.force_login(self.bob)
        self.assertEqual(self.client.get(url).status_code, 404)

    def test_deleting_an_account_deletes_only_its_projects(self):
        Project.objects.create(owner=self.bob, name="a-bob")
        self.alice.delete()
        self.assertEqual(list(Project.objects.values_list("name", flat=True)), ["a-bob"])
