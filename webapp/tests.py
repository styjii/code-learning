from unittest import mock

from django.contrib.auth import get_user_model
from django.contrib.staticfiles import finders
from django.test import Client, TestCase, override_settings
from django.urls import reverse


class HomeViewTests(TestCase):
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
