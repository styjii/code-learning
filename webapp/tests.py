from unittest import mock

from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.test import Client, RequestFactory, TestCase, override_settings
from django.views import defaults as default_views
from django.views.csrf import csrf_failure
from django.urls import reverse


class HomeViewTests(TestCase):
    @override_settings(PUBLIC_COURSES=False)  # le site privé est le réglage par défaut
    def test_anonymous_is_redirected_to_login(self):
        response = self.client.get(reverse("index"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('index')}")

    def test_home_page_for_logged_user(self):
        get_user_model().objects.create_user("lecteur", password="Mot-de-passe-solide-42")
        self.client.login(username="lecteur", password="Mot-de-passe-solide-42")
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)


PASSWORD = "Mot-de-passe-solide-42"


@override_settings(DEBUG=False)  # production : Django rend templates/404.html
class NotFoundPageTests(TestCase):
    """Page 404 personnalisée (templates/404.html, static/css/error.css)."""

    def setUp(self):
        get_user_model().objects.create_user("lecteur", password=PASSWORD)

    def login(self):
        self.client.login(username="lecteur", password=PASSWORD)

    def assertCustom404(self, response):
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, "404.html")
        self.assertContains(response, "Page introuvable", status_code=404)

    # --- la page ----------------------------------------------------------------------------------
    def test_unknown_url_renders_the_custom_page_with_status_404(self):
        for path in ("/n-existe-pas/", "/a/b/c/d/", "/language/inconnu/", "/editor/inconnu/", "/admin/", "/n-existe-pas"):
            with self.subTest(path=path):
                self.assertCustom404(self.client.get(path))

    def test_page_content(self):
        response = self.client.get("/n-existe-pas/")
        self.assertContains(response, "404", status_code=404)
        self.assertContains(response, f'href="{reverse("index")}"', status_code=404)  # bouton « Retour à l'accueil »
        self.assertContains(response, "Retour à l'accueil", status_code=404)
        self.assertContains(response, 'id="toggle-theme"', status_code=404)  # thème clair / sombre
        self.assertContains(response, "css/error.css", status_code=404)
        self.assertContains(response, 'name="viewport"', status_code=404)  # responsive
        self.assertEqual(response["Content-Type"], "text/html; charset=utf-8")

    def test_stylesheet_exists(self):
        self.assertIsNotNone(finders.find("css/error.css"))

    def test_same_page_for_logged_in_and_anonymous_visitors(self):
        self.assertCustom404(self.client.get("/n-existe-pas/"))  # pas de redirection vers la connexion
        self.login()
        self.assertCustom404(self.client.get("/n-existe-pas/"))

    def test_other_methods_also_get_404_not_403(self):
        client = Client(enforce_csrf_checks=True)
        for method in ("post", "put", "delete"):
            with self.subTest(method=method):
                self.assertEqual(getattr(client, method)("/n-existe-pas/").status_code, 404)

    def test_user_input_is_not_reflected(self):
        response = self.client.get("/<script>alert(1)</script>/")
        self.assertEqual(response.status_code, 404)
        self.assertNotContains(response, "<script>alert", status_code=404)

    def test_http404_raised_by_a_view_uses_the_page(self):
        self.login()
        with mock.patch("language.views.PAGES", {}):  # la route existe, la vue lève Http404
            self.assertCustom404(self.client.get(reverse("python")))

    # --- DEBUG -------------------------------------------------------------------------------------
    @override_settings(DEBUG=True)
    def test_debug_keeps_status_404_with_djangos_technical_page(self):
        response = self.client.get("/n-existe-pas/")
        self.assertEqual(response.status_code, 404)
        self.assertTemplateNotUsed(response, "404.html")

    # --- le reste du site est inchangé ----------------------------------------------------------------
    @override_settings(PUBLIC_COURSES=False)  # le site privé est le réglage par défaut
    def test_existing_pages_are_not_affected(self):
        self.assertEqual(self.client.get(reverse("login")).status_code, 200)
        self.assertRedirects(self.client.get(reverse("index")), f"{reverse('login')}?next={reverse('index')}")
        self.login()
        self.assertEqual(self.client.get(reverse("index")).status_code, 200)
        self.assertEqual(self.client.get(reverse("logout")).status_code, 405)  # autre erreur : non masquée

    def test_api_keeps_its_own_errors(self):
        # Sans connexion : 401 JSON (et non 404).
        response = self.client.get("/editor/api/codelab-js/projects/", HTTP_ACCEPT="application/json")
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response["Content-Type"], "application/json")
        # Ressource absente : 404 JSON de DRF, pas la page HTML.
        self.login()
        response = self.client.get("/editor/api/codelab-js/projects/999999/")
        self.assertEqual(response.status_code, 404)
        self.assertTemplateNotUsed(response, "404.html")
        self.assertIn("json", response["Content-Type"])

    def test_preview_keeps_its_own_404_response(self):
        self.login()
        response = self.client.get(reverse("preview-display", args=["inexistant"]))
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, "Preview not found or expired.", status_code=404)
        self.assertTemplateNotUsed(response, "404.html")


class HealthTests(TestCase):
    """Sonde de santé /healthz/ : publique, jamais redirigée vers HTTPS, jamais mise en cache."""

    def test_ok(self):
        response = self.client.get("/healthz/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})
        self.assertIn("no-store", response["Cache-Control"])

    def test_head_is_allowed_and_post_is_not(self):
        self.assertEqual(self.client.head("/healthz/").status_code, 200)
        self.assertEqual(self.client.post("/healthz/").status_code, 405)

    def test_reports_an_unreachable_database(self):
        with mock.patch("webapp.views.connection") as connection, self.assertLogs("webapp.views", "ERROR"):
            connection.cursor.side_effect = RuntimeError("base injoignable")
            response = self.client.get("/healthz/")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "error"})
        self.assertNotIn("injoignable", response.content.decode())  # aucun détail interne

    @override_settings(SECURE_SSL_REDIRECT=True)
    def test_is_not_redirected_to_https(self):
        client = Client()  # nouveau client : le middleware relit SECURE_SSL_REDIRECT
        self.assertEqual(client.get("/healthz/").status_code, 200)
        self.assertEqual(client.get("/n-existe-pas/").status_code, 301)  # le reste, lui, est redirigé


class PopulateStepErrorTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user("lecteur", password=PASSWORD)
        self.client.login(username="lecteur", password=PASSWORD)

    def test_error_details_go_to_the_logs_not_to_the_client(self):
        with mock.patch("webapp.views.process_language_entry", side_effect=RuntimeError("/srv/secret/cours.md")):
            with self.assertLogs("webapp.views", "ERROR") as logs:
                response = self.client.get("/populate-step/?index=0")
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json()["status"], "error")
        self.assertNotIn("/srv/secret", response.content.decode())
        self.assertIn("/srv/secret/cours.md", "\n".join(logs.output))  # la trace complète est bien journalisée

    @override_settings(DEBUG=True)
    def test_details_are_shown_in_development(self):
        with mock.patch("webapp.views.process_language_entry", side_effect=RuntimeError("détail utile")):
            response = self.client.get("/populate-step/?index=0")
        self.assertEqual(response.json()["message"], "détail utile")

    def test_invalid_index_is_a_400(self):
        self.assertEqual(self.client.get("/populate-step/?index=abc").status_code, 400)


class CompressionTests(TestCase):
    def test_pages_are_gzipped_when_the_browser_accepts_it(self):
        get_user_model().objects.create_user("lecteur", password=PASSWORD)
        self.client.login(username="lecteur", password=PASSWORD)
        compressed = self.client.get("/", HTTP_ACCEPT_ENCODING="gzip, deflate")
        self.assertEqual(compressed["Content-Encoding"], "gzip")
        self.assertIn("Accept-Encoding", compressed["Vary"])
        self.assertNotIn("Content-Encoding", self.client.get("/"))


class ErrorPagesTests(TestCase):
    """Pages 400 / 403 / 403 CSRF / 500 : même habillage que la 404, statut HTTP correct, rendues sans contexte."""

    def setUp(self):
        self.request = RequestFactory().get("/")

    def assertErrorPage(self, response, status, title):
        self.assertEqual(response.status_code, status)
        html = response.content.decode()
        self.assertIn(title, html)
        self.assertIn("css/error.css", html)
        self.assertIn('name="robots" content="noindex, nofollow"', html)
        self.assertIn(f">{status}</p>", html)

    def test_handlers_render_the_custom_templates(self):
        self.assertErrorPage(default_views.bad_request(self.request, Exception()), 400, "Requête invalide")
        self.assertErrorPage(default_views.permission_denied(self.request, Exception()), 403, "Accès refusé")
        self.assertErrorPage(csrf_failure(self.request, reason="test"), 403, "Vérification de sécurité échouée")
        # Django rend la 500 sans requête ni contexte : le gabarit ne doit en dépendre ni directement ni via base.html.
        self.assertErrorPage(default_views.server_error(self.request), 500, "Une erreur est survenue")

    def test_error_pages_link_back_to_the_site(self):
        for response in (default_views.permission_denied(self.request, Exception()), default_views.server_error(self.request)):
            self.assertIn(f'href="{reverse("index")}"', response.content.decode())
        self.assertIn(f'href="{reverse("login")}"', csrf_failure(self.request, reason="test").content.decode())

    def test_real_csrf_failure_shows_the_page(self):
        response = Client(enforce_csrf_checks=True).post(reverse("login"), {"username": "a", "password": "b"})
        self.assertErrorPage(response, 403, "Vérification de sécurité échouée")

    def test_unexpected_exception_shows_the_500_page_and_is_logged(self):
        get_user_model().objects.create_user("lecteur", password=PASSWORD)
        client = Client(raise_request_exception=False)
        client.login(username="lecteur", password=PASSWORD)
        with mock.patch("webapp.views.render", side_effect=RuntimeError("boom")), self.assertLogs("django.request", "ERROR") as logs:
            response = client.get("/")
        self.assertErrorPage(response, 500, "Une erreur est survenue")
        self.assertNotIn("boom", response.content.decode())
        self.assertIn("boom", "\n".join(logs.output))  # l'erreur 500 est bien journalisée (trace complète)

    def test_unknown_host_is_a_400_page(self):
        response = Client().get("/", HTTP_HOST="pirate.example.net")
        self.assertErrorPage(response, 400, "Requête invalide")
