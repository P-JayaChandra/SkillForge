from django.test import TestCase
from django.urls import reverse
class PublicPagesTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("home")); self.assertEqual(response.status_code, 200)
    def test_register_page_loads(self):
        response = self.client.get(reverse("register")); self.assertEqual(response.status_code, 200)
