from django.test import TestCase
from django.urls import reverse
class CertificatesSmokeTests(TestCase):
    def test_module_url_requires_login_or_loads(self):
        response=self.client.get(reverse("certificates"))
        self.assertIn(response.status_code,[200,302])
