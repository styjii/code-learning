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
