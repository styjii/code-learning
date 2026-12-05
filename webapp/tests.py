from django.contrib.auth import get_user_model
from django.test import TestCase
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
