from io import StringIO
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import resolve, reverse

from . import services
from .config import PAGE_CONFIG
from .models import PageContent
from .views import MarkdownPageView


class LanguageUrlsTests(TestCase):
    def test_every_page_has_a_route(self):
        for key in PAGE_CONFIG:
            with self.subTest(key=key):
                self.assertEqual(resolve(reverse(key)).func.view_class, MarkdownPageView)


class LanguageViewsTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user("lecteur", password="Mot-de-passe-solide-42")

    @override_settings(PUBLIC_COURSES=False)  # le site privé est le réglage par défaut
    def test_anonymous_is_redirected_to_login(self):
        response = self.client.get(reverse("python"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('python')}")

    def test_page_renders_course_content(self):
        self.client.login(username="lecteur", password="Mot-de-passe-solide-42")
        with mock.patch("language.views.get_page_html", return_value="<p>Contenu</p>"):
            response = self.client.get(reverse("python"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "language/index.html")
        self.assertContains(response, "<p>Contenu</p>")

    def test_missing_markdown_shows_a_notice(self):
        self.client.login(username="lecteur", password="Mot-de-passe-solide-42")
        with mock.patch("language.views.get_page_html", side_effect=FileNotFoundError), \
                self.assertLogs("language.views", level="ERROR"):
            response = self.client.get(reverse("python"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "introuvable")


class PageCacheTests(TestCase):
    def test_cached_page_is_served_without_taking_the_lock(self):
        """Cas courant : les requêtes ne doivent pas s'attendre entre elles (le verrou ne protège que la conversion)."""
        PageContent.objects.create(key="css", content="<p>en cache</p>", signature=services._signature("css"))
        lock = mock.MagicMock()
        lock.__enter__.side_effect = AssertionError("verrou pris pour une page déjà en base")
        with mock.patch.object(services, "_lock", lock):
            self.assertEqual(services.get_page_html("css"), "<p>en cache</p>")

    def test_conversion_is_not_repeated_when_another_request_just_did_it(self):
        class ConcurrentRequestFinishesFirst:
            def __enter__(self_inner):
                PageContent.objects.create(key="css", content="<p>autre requête</p>", signature=services._signature("css"))

            def __exit__(self_inner, *exc):
                return False

        with mock.patch.object(services, "_lock", ConcurrentRequestFinishesFirst()), \
                mock.patch.object(services, "MarkdownToTabbedHTML") as converter:
            self.assertEqual(services.get_page_html("css"), "<p>autre requête</p>")
        converter.assert_not_called()

    def test_stale_keys_ignores_a_missing_markdown_file(self):
        def signature(key):
            if key == "css":
                raise FileNotFoundError(key)
            return "signature"

        with mock.patch.object(services, "_signature", side_effect=signature), self.assertLogs("language.services", "WARNING"):
            stale = services.stale_keys()
        self.assertNotIn("css", stale)  # l'accueil ne doit pas échouer à cause d'un cours dont le fichier manque
        self.assertIn("python", stale)


class WarmCoursesCommandTests(TestCase):
    def run_command(self, *args, stale):
        out = StringIO()
        target = "language.management.commands.warm_courses"
        with mock.patch(f"{target}.stale_keys", return_value=stale), mock.patch(f"{target}.get_page_html") as generate:
            call_command("warm_courses", *args, stdout=out)
        return generate, out.getvalue()

    def test_generates_only_stale_pages(self):
        generate, output = self.run_command(stale=["css", "python"])
        self.assertEqual([c.args[0] for c in generate.call_args_list], ["css", "python"])
        self.assertTrue(all(c.kwargs == {"force": False} for c in generate.call_args_list))
        self.assertIn("2 page(s) préparée(s)", output)

    def test_force_regenerates_every_page(self):
        generate, output = self.run_command("--force", stale=[])
        self.assertEqual([c.args[0] for c in generate.call_args_list], list(PAGE_CONFIG))
        self.assertTrue(all(c.kwargs == {"force": True} for c in generate.call_args_list))

    def test_nothing_to_do(self):
        generate, output = self.run_command(stale=[])
        generate.assert_not_called()
        self.assertIn("déjà à jour", output)
