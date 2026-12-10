from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from courses.models import Course, Enrollment


class PublicAndDashboardTests(TestCase):
    def test_home_and_register_pages_load(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        self.assertEqual(self.client.get(reverse("register")).status_code, 200)

    def test_dashboard_displays_enrolled_course_link(self):
        user = User.objects.create_user(username="dashuser", password="Password123!")
        course = Course.objects.create(
            title="Dashboard Course", slug="dash-course", description="Desc", instructor=user, is_published=True
        )
        Enrollment.objects.create(student=user, course=course, progress=25)
        self.client.force_login(user)
        resp = self.client.get(reverse("dashboard"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, reverse("course_detail", args=[course.slug]))
