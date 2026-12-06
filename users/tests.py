from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User


class UserTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser", password="TestPass123!"
        )

    def test_registration_page_opens(self):
        response = self.client.get(reverse("register"))

        self.assertEqual(response.status_code, 200)

    def test_user_can_register(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "newuser",
                "password1": "StrongPass123!",
                "password2": "StrongPass123!",
            },
        )

        self.assertRedirects(response, reverse("home"))
        self.assertTrue(User.objects.filter(username="newuser").exists())

    def test_login_page_opens(self):
        response = self.client.get(reverse("login"))

        self.assertEqual(response.status_code, 200)

    def test_user_can_login(self):
        response = self.client.post(
            reverse("login"), {"username": "testuser", "password": "TestPass123!"}
        )

        self.assertRedirects(response, reverse("home"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_user_can_logout(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("home"))
        self.assertFalse(response.wsgi_request.user.is_authenticated)
