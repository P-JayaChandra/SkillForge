from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import LearningActivity


class AnalyticsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="ana", password="Password123!")

    def test_analytics_requires_login_and_lists_user_activity(self):
        url = reverse("analytics")
        self.assertEqual(self.client.get(url).status_code, 302)
        LearningActivity.objects.create(user=self.user, activity_type="lesson", details="Finished Lesson 1", points=10)
        self.client.force_login(self.user)
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Finished Lesson 1")
