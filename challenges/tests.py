from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Challenge, Submission


class ChallengesTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="coder", password="Password123!")
        self.challenge = Challenge.objects.create(
            title="Two Sum", slug="two-sum-test", statement="Find two numbers.", is_published=True
        )

    def test_submit_challenge_stores_solution_safely(self):
        self.client.force_login(self.user)
        url = reverse("challenge_detail", args=[self.challenge.slug])
        resp = self.client.post(url, {"language": "python", "source_code": "def solve(): pass"})
        self.assertRedirects(resp, url)
        self.assertEqual(Submission.objects.filter(student=self.user, challenge=self.challenge).count(), 1)
