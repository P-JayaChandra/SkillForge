from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import CodeSnippet


class PlaygroundTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="dev", password="Password123!")

    def test_create_and_delete_snippet(self):
        self.client.force_login(self.user)
        url = reverse("playground")
        self.client.post(url, {"title": "Hello", "language": "python", "source_code": "print('hi')"})
        snippet = CodeSnippet.objects.get(owner=self.user)
        self.assertEqual(snippet.title, "Hello")
        del_resp = self.client.post(reverse("snippet_delete", args=[snippet.pk]))
        self.assertRedirects(del_resp, url)
        self.assertFalse(CodeSnippet.objects.filter(pk=snippet.pk).exists())
