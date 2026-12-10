from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import CareerProfile, InterviewQuestion


class CareerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="seeker", password="Password123!")

    def test_career_view_requires_login_and_loads_profile(self):
        url = reverse("career")
        self.assertEqual(self.client.get(url).status_code, 302)
        CareerProfile.objects.create(user=self.user, target_role="Python Developer")
        InterviewQuestion.objects.create(category="python", prompt="What is a generator?")
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(url).status_code, 200)
