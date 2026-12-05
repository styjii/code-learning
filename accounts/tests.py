from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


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
