from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from courses.models import Course, Enrollment
from .models import Lesson, LessonProgress


class LessonsDirectoryTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="reader", password="Password123!")
        self.course = Course.objects.create(
            title="Sample", slug="sample-lessons", description="Desc", instructor=self.user, is_published=True
        )
        self.lesson = Lesson.objects.create(
            course=self.course, title="Intro Lesson", content="Body", order=1, is_preview=True
        )

    def test_lessons_page_shows_lesson_link_and_completed_status(self):
        url = reverse("lessons")
        self.assertEqual(self.client.get(url).status_code, 302)
        Enrollment.objects.create(student=self.user, course=self.course)
        LessonProgress.objects.create(student=self.user, lesson=self.lesson)
        self.client.force_login(self.user)
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, reverse("course_lesson", args=[self.course.slug, self.lesson.pk]))
        self.assertContains(resp, "Completed")
