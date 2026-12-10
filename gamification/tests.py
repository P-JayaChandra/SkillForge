from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Achievement, UserAchievement, XPTransaction


class GamificationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="achiever", password="Password123!")

    def test_achievements_page_and_xp_transaction(self):
        ach = Achievement.objects.create(name="Starter", description="Started learning", xp_reward=25)
        UserAchievement.objects.create(user=self.user, achievement=ach)
        XPTransaction.objects.create(user=self.user, amount=25, reason="Starter achievement")
        self.client.force_login(self.user)
        resp = self.client.get(reverse("gamification"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Starter")
