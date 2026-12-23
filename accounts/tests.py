import re
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.core.cache import cache
from django.core.exceptions import ImproperlyConfigured
from django.test import Client, SimpleTestCase, TestCase
from django.urls import URLResolver, get_resolver, resolve, reverse

from dotenv import dotenv_values

from config import settings as project_settings


class LoginViewTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user("alice", password="Mot-de-passe-solide-42")

    def test_login_page_is_public(self):
        self.assertEqual(self.client.get(reverse("login")).status_code, 200)

    def test_valid_credentials_log_in(self):
        response = self.client.post(reverse("login"), {"username": "alice", "password": "Mot-de-passe-solide-42"})
        self.assertEqual(response.status_code, 302)
        self.assertIn("_auth_user_id", self.client.session)

    def test_wrong_password_is_refused(self):
        response = self.client.post(reverse("login"), {"username": "alice", "password": "faux"})
        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_requires_post(self):
        self.client.login(username="alice", password="Mot-de-passe-solide-42")
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)
        self.assertEqual(self.client.post(reverse("logout")).status_code, 302)


PASSWORD = "Mot-de-passe-solide-42"
# Ancien chemin par défaut de Django : il ne doit plus rien servir.
OLD_ADMIN_PATHS = ["/admin/", "/admin", "/admin/login/", "/admin/auth/user/", "/admin/jsi18n/", "/admin/language/pagecontent/"]


class AdminUrlTests(TestCase):
    """L'administration vit sous settings.ADMIN_URL (DJANGO_ADMIN_URL) et plus sous /admin/."""

    def setUp(self):
        cache.clear()  # compteurs de tentatives de connexion
        self.addCleanup(cache.clear)
        User = get_user_model()
        self.superuser = User.objects.create_superuser("root", "root@example.com", PASSWORD)
        self.staff = User.objects.create_user("staff", password=PASSWORD, is_staff=True)  # aucune permission
        self.user = User.objects.create_user("alice", password=PASSWORD)  # pas membre du personnel

    # --- le chemin -----------------------------------------------------------------------------
    def test_admin_is_served_under_the_configured_url(self):
        self.assertEqual(reverse("admin:index"), "/" + settings.ADMIN_URL)
        self.assertTrue(settings.ADMIN_URL.endswith("/"))
        self.assertFalse(settings.ADMIN_URL.startswith("/"))

    def test_configured_url_is_not_shadowed_by_another_route(self):
        match = resolve(reverse("admin:index"))
        self.assertEqual(match.namespace, "admin")
        self.assertEqual(match.url_name, "index")

    def test_reserved_prefixes_match_the_url_configuration(self):
        """ADMIN_URL_RESERVED est écrit à la main : il doit couvrir tous les préfixes de config/urls.py."""
        def first_segments(patterns):
            for pattern in patterns:
                route = str(pattern.pattern)
                if route == "" and isinstance(pattern, URLResolver):
                    yield from first_segments(pattern.url_patterns)
                elif route:
                    yield route.split("/")[0]

        actual = set(first_segments(get_resolver().url_patterns)) - {settings.ADMIN_URL.split("/")[0]}
        self.assertLessEqual(actual, project_settings.ADMIN_URL_RESERVED)

    # --- l'ancien chemin -------------------------------------------------------------------------
    def test_old_admin_path_serves_nothing(self):
        for label, login in (("anonyme", None), ("utilisateur", self.user), ("super-utilisateur", self.superuser)):
            client = Client()
            if login:
                client.force_login(login)
            for path in OLD_ADMIN_PATHS:
                with self.subTest(visiteur=label, path=path):
                    response = client.get(path)
                    self.assertEqual(response.status_code, 404)
                    self.assertNotIn("Location", response.headers)  # pas même une redirection vers la connexion

    def test_old_admin_path_refuses_post(self):
        self.client.force_login(self.superuser)
        response = self.client.post("/admin/login/", {"username": "root", "password": PASSWORD})
        self.assertEqual(response.status_code, 404)

    # --- authentification et permissions inchangées -------------------------------------------------
    def test_anonymous_is_sent_to_the_login_form(self):
        response = self.client.get(reverse("admin:index"))
        self.assertRedirects(
            response, f"{reverse('admin:login')}?next={reverse('admin:index')}", fetch_redirect_response=False
        )

    def test_admin_login_form_is_the_throttled_project_form(self):
        response = self.client.get(reverse("admin:login"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "accounts/login.html")

    def test_admin_login_flow_on_the_new_url(self):
        index = reverse("admin:index")
        response = self.client.post(
            reverse("admin:login"), {"username": "root", "password": PASSWORD, "next": index}
        )
        self.assertRedirects(response, index, fetch_redirect_response=False)
        self.assertEqual(self.client.get(index).status_code, 200)

    def test_admin_login_is_still_throttled(self):
        url = reverse("admin:login")
        for _ in range(settings.LOGIN_MAX_ATTEMPTS):
            self.assertEqual(self.client.post(url, {"username": "root", "password": "faux"}).status_code, 200)
        # Bloqué : même le bon mot de passe est refusé pendant le blocage.
        self.assertEqual(self.client.post(url, {"username": "root", "password": PASSWORD}).status_code, 429)
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_permissions_are_unchanged(self):
        users = reverse("admin:auth_user_changelist")
        # Connecté mais hors personnel : renvoyé vers la connexion de l'admin.
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 302)
        self.assertEqual(self.client.get(users).status_code, 302)
        # Personnel sans permission : tableau de bord oui, liste des utilisateurs non.
        self.client.force_login(self.staff)
        self.assertEqual(self.client.get(reverse("admin:index")).status_code, 200)
        self.assertEqual(self.client.get(users).status_code, 403)
        # Une permission précise ouvre exactement ce qu'elle couvre.
        self.staff.user_permissions.add(Permission.objects.get(codename="view_user"))
        self.client.force_login(get_user_model().objects.get(pk=self.staff.pk))  # recharge le cache de permissions
        self.assertEqual(self.client.get(users).status_code, 200)
        self.assertEqual(self.client.get(reverse("admin:auth_user_add")).status_code, 403)
        # Super-utilisateur : tout.
        self.client.force_login(self.superuser)
        self.assertEqual(self.client.get(users).status_code, 200)

    def test_csrf_protection_is_still_enforced(self):
        client = Client(enforce_csrf_checks=True)
        client.force_login(self.superuser)
        response = client.post(
            reverse("admin:auth_user_add"),
            {"username": "bob", "password1": "Autre-mot-de-passe-91", "password2": "Autre-mot-de-passe-91"},
        )
        self.assertEqual(response.status_code, 403)
        self.assertFalse(get_user_model().objects.filter(username="bob").exists())

    # --- l'administration fonctionne ---------------------------------------------------------------
    def test_admin_pages_work_for_a_superuser(self):
        self.client.force_login(self.superuser)
        pk = self.superuser.pk
        pages = [
            reverse("admin:index"),
            reverse("admin:password_change"),
            reverse("admin:jsi18n"),
            reverse("admin:app_list", kwargs={"app_label": "auth"}),
            reverse("admin:app_list", kwargs={"app_label": "language"}),
            reverse("admin:auth_user_changelist"),
            reverse("admin:auth_user_changelist") + "?q=root",
            reverse("admin:auth_user_add"),
            reverse("admin:auth_user_change", args=[pk]),
            reverse("admin:auth_user_history", args=[pk]),
            reverse("admin:auth_user_delete", args=[pk]),
            reverse("admin:auth_user_password_change", args=[pk]),
            reverse("admin:auth_group_changelist"),
            reverse("admin:auth_group_add"),
            reverse("admin:language_pagecontent_changelist"),
            reverse("admin:language_pagecontent_add"),
        ]
        for url in pages:
            with self.subTest(url=url):
                self.assertTrue(url.startswith("/" + settings.ADMIN_URL))
                self.assertEqual(self.client.get(url).status_code, 200)

    def test_admin_links_stay_under_the_new_url(self):
        """Aucun lien de l'admin ne doit ramener vers l'ancien chemin."""
        self.client.force_login(self.superuser)
        for url in (reverse("admin:index"), reverse("admin:auth_user_changelist"), reverse("admin:auth_user_add")):
            with self.subTest(url=url):
                html = self.client.get(url).content.decode()
                self.assertIn(f'href="/{settings.ADMIN_URL}', html)
                self.assertNotIn('href="/admin/', html)
                self.assertNotIn('action="/admin/', html)

    def test_admin_can_create_a_user_and_log_out(self):
        self.client.force_login(self.superuser)
        response = self.client.post(
            reverse("admin:auth_user_add"),
            {"username": "bob", "password1": "Autre-mot-de-passe-91", "password2": "Autre-mot-de-passe-91"},
        )
        bob = get_user_model().objects.get(username="bob")
        self.assertRedirects(response, reverse("admin:auth_user_change", args=[bob.pk]), fetch_redirect_response=False)
        response = self.client.post(reverse("admin:logout"))
        self.assertRedirects(response, reverse("login"), fetch_redirect_response=False)
        self.assertNotIn("_auth_user_id", self.client.session)


class NormalizeAdminUrlTests(SimpleTestCase):
    """Validation de DJANGO_ADMIN_URL (config/settings.py)."""

    def test_normalizes_slashes_and_spaces(self):
        for raw in ("q7Zk-m2Xv9Lp", "/q7Zk-m2Xv9Lp", "q7Zk-m2Xv9Lp/", "  /q7Zk-m2Xv9Lp/  "):
            with self.subTest(raw=raw):
                self.assertEqual(project_settings.normalize_admin_url(raw), "q7Zk-m2Xv9Lp/")

    def test_accepts_nested_paths(self):
        self.assertEqual(project_settings.normalize_admin_url("k3x9q2m7/p4w8"), "k3x9q2m7/p4w8/")

    def test_development_default_is_valid(self):
        self.assertEqual(project_settings.normalize_admin_url(project_settings.ADMIN_URL_DEV_DEFAULT),
                         project_settings.ADMIN_URL_DEV_DEFAULT + "/")

    def test_rejects_predictable_names(self):
        for raw in ("admin", "ADMIN", "Administrator", "administration", "dashboard", "backoffice", "back-office",
                    "wp-admin", "django-admin", "admin2024", "admin-01", "gestion", "x7k2m9pq/admin"):
            with self.subTest(raw=raw), self.assertRaises(ImproperlyConfigured):
                project_settings.normalize_admin_url(raw)

    def test_rejects_too_short_or_empty(self):
        for raw in ("", "   ", "/", "k3x9", "a/b/c"):
            with self.subTest(raw=raw), self.assertRaises(ImproperlyConfigured):
                project_settings.normalize_admin_url(raw)

    def test_rejects_unsafe_characters(self):
        for raw in ("q7Zk m2Xv9Lp", "q7Zk.m2Xv9Lp", "q7Zk//m2Xv9Lp", "q7Zk?x=1abcd", "../q7Zk-m2Xv9Lp", "é7Zk-m2Xv9Lp"):
            with self.subTest(raw=raw), self.assertRaises(ImproperlyConfigured):
                project_settings.normalize_admin_url(raw)

    def test_rejects_prefixes_used_by_the_application(self):
        for raw in ("accounts", "language/k3x9q2m7", "editor/k3x9q2m7", "populate-step", "Accounts/k3x9q2m7"):
            with self.subTest(raw=raw), self.assertRaises(ImproperlyConfigured):
                project_settings.normalize_admin_url(raw)


class EnvExampleTests(SimpleTestCase):
    """.env.example doit rester le reflet exact des variables lues par config/settings.py."""

    # Lues par Django lui-même (createsuperuser --noinput), pas par config/settings.py.
    DJANGO_NATIVE = {"DJANGO_SUPERUSER_USERNAME", "DJANGO_SUPERUSER_EMAIL", "DJANGO_SUPERUSER_PASSWORD"}

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        path = Path(settings.BASE_DIR) / ".env.example"
        assert path.is_file(), ".env.example est introuvable à la racine du projet."
        # Octets bruts : read_text() convertirait « \r\n » en « \n » et masquerait des fins de ligne Windows,
        # qui laissent un « \r » dans les valeurs lues par « source .env » ou « docker --env-file ».
        cls.text = path.read_bytes().decode("utf-8")
        cls.values = dotenv_values(path)
        cls.active = set(cls.values)
        cls.optional = set(re.findall(r"^# ((?:DJANGO|EDITOR)_[A-Z_]+)=", cls.text, re.M))  # « # NOM=valeur »
        source = Path(project_settings.__file__).read_text(encoding="utf-8")
        cls.used = set(re.findall(r'(?:env_bool|env_list|env_int|environ\.get)\(\s*"((?:DJANGO|EDITOR)_[A-Z_]+)"', source))

    def test_the_scan_finds_the_settings(self):
        self.assertIn("DJANGO_SECRET_KEY", self.used)
        self.assertIn("DJANGO_ADMIN_URL", self.used)
        self.assertGreaterEqual(len(self.used), 20)  # garde-fou : l'analyse du code ne doit pas devenir muette

    def test_every_variable_read_by_the_code_is_documented(self):
        self.assertEqual(sorted(self.used - self.active - self.optional), [])

    def test_no_obsolete_variable(self):
        self.assertEqual(sorted((self.active | self.optional) - self.used - self.DJANGO_NATIVE), [])

    def test_file_is_well_formed(self):
        self.assertEqual([name for name, value in self.values.items() if value is None], [])
        self.assertNotIn("\r", self.text, ".env.example doit avoir des fins de ligne LF (voir .gitattributes)")

    def test_no_secret_in_the_template(self):
        sensitive = re.compile(r"SECRET|PASSWORD|TOKEN|KEY")
        self.assertEqual({k: v for k, v in self.values.items() if sensitive.search(k) and v}, {})
        self.assertEqual(re.findall(r"^#\s*\w*(?:SECRET|PASSWORD|TOKEN)\w*=\S+", self.text, re.M), [])


class NormalizeSiteUrlTests(SimpleTestCase):
    """Validation de DJANGO_SITE_URL (config/settings.py)."""

    def test_normalizes(self):
        for raw, expected in (("https://cours.example.com", "https://cours.example.com"),
                              (" https://Cours.Example.com/ ", "https://cours.example.com"),
                              ("http://localhost:8000/", "http://localhost:8000"), ("", ""), ("   ", "")):
            with self.subTest(raw=raw):
                self.assertEqual(project_settings.normalize_site_url(raw), expected)

    def test_rejects_anything_but_scheme_and_host(self):
        for raw in ("cours.example.com", "ftp://cours.example.com", "https://", "https://cours.example.com/cours",
                    "https://cours.example.com?a=1", "https://cours.example.com#haut", "//cours.example.com"):
            with self.subTest(raw=raw), self.assertRaises(ImproperlyConfigured):
                project_settings.normalize_site_url(raw)


class ProductionSettingsTests(SimpleTestCase):
    """Réglages de production qui ne se voient pas dans le comportement des pages."""

    def test_sqlite_is_tuned_for_concurrent_workers(self):
        options = settings.DATABASES["default"]["OPTIONS"]
        self.assertGreaterEqual(options["timeout"], 20)  # attend un verrou au lieu d'échouer aussitôt
        self.assertEqual(options["transaction_mode"], "IMMEDIATE")
        self.assertIn("journal_mode=WAL", options["init_command"])

    def test_server_errors_reach_the_console_even_with_debug_off(self):
        """Sans LOGGING, Django n'écrit aucune erreur 500 quand DEBUG=0 : on exige un gestionnaire explicite."""
        logging_config = project_settings.LOGGING
        self.assertEqual(logging_config["loggers"]["django"]["handlers"], ["console"])
        self.assertEqual(logging_config["handlers"]["console"]["class"], "logging.StreamHandler")
        for app in ("accounts", "editor", "language", "webapp", "seo"):
            self.assertEqual(logging_config["loggers"][app]["handlers"], ["console"])

    def test_middleware_order(self):
        middleware = settings.MIDDLEWARE
        self.assertEqual(middleware[0], "django.middleware.gzip.GZipMiddleware")  # compresse la réponse finale
        # « noindex » doit aussi être posé sur la redirection vers la connexion : il passe donc avant l'authentification.
        self.assertLess(middleware.index("seo.middleware.RobotsTagMiddleware"),
                        middleware.index("accounts.middleware.StrictLoginRequiredMiddleware"))
