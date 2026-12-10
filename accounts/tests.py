from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import AccountProfile


class AccountsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="alice", password="Password123!")

    def test_login_and_register_pages_load(self):
        self.assertEqual(self.client.get(reverse("login")).status_code, 200)
        self.assertEqual(self.client.get(reverse("register")).status_code, 200)

    def test_profile_requires_login_and_updates_account_profile(self):
        self.assertEqual(self.client.get(reverse("profile")).status_code, 302)
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("profile"),
            {"display_name": "Alice Dev", "bio": "Python learner", "learning_goal": "Backend"},
        )
        self.assertRedirects(response, reverse("profile"))
        profile = AccountProfile.objects.get(user=self.user)
        self.assertEqual(str(profile), "Alice Dev")
