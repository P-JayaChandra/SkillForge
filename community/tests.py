from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Discussion, Comment


class CommunityTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="poster", password="Password123!")

    def test_publish_discussion_and_comment(self):
        self.client.force_login(self.user)
        resp = self.client.post(reverse("community"), {"title": "Help with loops", "body": "How do ranges work?"})
        self.assertRedirects(resp, reverse("community"))
        disc = Discussion.objects.get(author=self.user)
        detail_url = reverse("discussion_detail", args=[disc.pk])
        self.client.post(detail_url, {"body": "Use range(start, stop)."})
        self.assertEqual(Comment.objects.filter(discussion=disc).count(), 1)
