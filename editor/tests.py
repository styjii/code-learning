import re

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class EditorViewsTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user("alice", password="Mot-de-passe-solide-42")

    def test_anonymous_is_redirected_to_login(self):
        url = reverse("editor", args=["codelab-js"])
        self.assertRedirects(self.client.get(url), f"{reverse('login')}?next={url}")

    def test_editor_pages_render(self):
        self.client.login(username="alice", password="Mot-de-passe-solide-42")
        for editor in ("codelab-js", "codelab-py", "codelab-ts"):
            with self.subTest(editor=editor):
                self.assertEqual(self.client.get(reverse("editor", args=[editor])).status_code, 200)

    def test_project_api_requires_login(self):
        response = self.client.get(reverse("project-list", args=["codelab-js"]))
        self.assertEqual(response.status_code, 401)

    def test_project_list_for_logged_user(self):
        self.client.login(username="alice", password="Mot-de-passe-solide-42")
        response = self.client.get(reverse("project-list", args=["codelab-js"]))
        self.assertEqual(response.status_code, 200)


class PreviewInputTests(TestCase):
    """L'aperçu reçoit des données du navigateur : une entrée invalide est une erreur 400, jamais un 500."""

    def setUp(self):
        get_user_model().objects.create_user("alice", password="Mot-de-passe-solide-42")
        self.client.login(username="alice", password="Mot-de-passe-solide-42")
        self.url = reverse("live-preview")

    def test_invalid_cdn_lists_are_a_400(self):
        for field in ("cdn_css", "cdn_js"):
            for raw in ("pas du json", "{", "5", '{"a": 1}', '"texte"', "[1, 2]", "[null]", '[["x"]]'):
                with self.subTest(field=field, raw=raw):
                    response = self.client.post(self.url, {"html": "<p>x</p>", field: raw})
                    self.assertEqual(response.status_code, 400)
                    self.assertIn(field, response.json())

    def test_valid_request_still_works(self):
        response = self.client.post(self.url, {
            "html": "<p>bonjour</p>", "cdn_css": '["https://cdn.example.com/a.css"]', "cdn_js": "[]"})
        self.assertEqual(response.status_code, 200)
        preview = self.client.get(response.json()["url"])
        self.assertContains(preview, "https://cdn.example.com/a.css")
        self.assertContains(preview, "<p>bonjour</p>")

    def test_cdn_lists_are_optional(self):
        self.assertEqual(self.client.post(self.url, {"html": "<p>x</p>"}).status_code, 200)


class EditorAccessibilityMarkupTests(TestCase):
    """Structure HTML des éditeurs : un titre h1, des dialogues nommés, des onglets propres (audit axe)."""

    def setUp(self):
        get_user_model().objects.create_user("alice", password="Mot-de-passe-solide-42")
        self.client.login(username="alice", password="Mot-de-passe-solide-42")

    def page(self, editor):
        return self.client.get(reverse("editor", args=[editor]))

    def test_each_editor_has_one_h1_naming_the_editor(self):
        for editor in ("codelab-js", "codelab-py", "codelab-ts"):
            with self.subTest(editor=editor):
                response = self.page(editor)
                label = next(e.label for e in response.context["editors"] if e.id == editor)
                html = response.content.decode()
                self.assertEqual(html.count("<h1"), 1)
                self.assertIn(f'<h1 class="sr-only">Éditeur de code en ligne : {label}</h1>', html)

    def test_dialogs_are_named_modal_dialogs(self):
        for editor in ("codelab-js", "codelab-py", "codelab-ts"):
            with self.subTest(editor=editor):
                html = self.page(editor).content.decode()
                dialogs = re.findall(r'<div class="custom-modal" role="dialog" aria-modal="true" aria-labelledby="([^"]+)">', html)
                self.assertEqual(html.count('<div class="custom-modal"'), len(dialogs))
                for ident in dialogs:
                    self.assertIn(f'id="{ident}"', html)

    def test_tablist_contains_only_tabs(self):
        for editor in ("codelab-js", "codelab-ts"):
            with self.subTest(editor=editor):
                html = self.page(editor).content.decode()
                start = html.index('role="tablist"')
                self.assertLess(html.index("</div>", start), html.index("file-tabs-end"))  # le bouton « Agrandir » est dehors

    def test_unnamed_controls_have_a_label(self):
        self.assertIn('id="restart-btn" aria-label="Redémarrer"', self.page("codelab-js").content.decode())
        self.assertIn('<div id="console" role="log" aria-label="Sortie du programme">', self.page("codelab-py").content.decode())
