from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from courses.models import Course
from .models import Certificate


class CertificatesTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="grad", password="Password123!")
        self.course = Course.objects.create(
            title="Python", slug="python-cert", description="Desc", instructor=self.user, is_published=True
        )

    def test_certificate_code_generated_and_listed(self):
        cert = Certificate.objects.create(student=self.user, course=self.course, title="Python Foundations")
        self.assertTrue(len(cert.certificate_code) >= 8)
        self.client.force_login(self.user)
        resp = self.client.get(reverse("certificates"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, cert.certificate_code)
