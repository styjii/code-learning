from unittest import mock

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import resolve, reverse

from .config import PAGE_CONFIG
from .views import MarkdownPageView


class LanguageUrlsTests(TestCase):
    def test_every_page_has_a_route(self):
        for key in PAGE_CONFIG:
            with self.subTest(key=key):
                self.assertEqual(resolve(reverse(key)).func.view_class, MarkdownPageView)


class LanguageViewsTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user("lecteur", password="Mot-de-passe-solide-42")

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
