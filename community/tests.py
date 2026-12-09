from django.test import TestCase
from django.urls import reverse
class CommunitySmokeTests(TestCase):
    def test_module_url_requires_login_or_loads(self):
        response=self.client.get(reverse("community"))
        self.assertIn(response.status_code,[200,302])
