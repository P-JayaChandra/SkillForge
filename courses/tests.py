from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse
from analytics.models import LearningActivity
from courses.models import Course, Enrollment
from lessons.models import Lesson, LessonProgress


class CoursesLearningFlowTests(TestCase):
    def setUp(self):
        self.instructor = User.objects.create_user(username="inst", password="Password123!")
        self.student = User.objects.create_user(username="learner", password="Password123!")
        self.course = Course.objects.create(
            title="Test Course",
            slug="test-course",
            description="Course description",
            instructor=self.instructor,
            is_published=True,
        )
        self.lesson_1 = Lesson.objects.create(
            course=self.course,
            title="Lesson One",
            content="First lesson body.",
            order=1,
            estimated_minutes=10,
            is_preview=True,
        )
        self.lesson_2 = Lesson.objects.create(
            course=self.course,
            title="Lesson Two",
            content="Second lesson body.",
            order=2,
            estimated_minutes=15,
            is_preview=False,
        )

    def test_module_url_requires_login_or_loads(self):
        response = self.client.get(reverse("courses"))
        self.assertIn(response.status_code, [200, 302])

    def test_preview_accessible_but_locked_lesson_requires_enrollment(self):
        preview_url = reverse("course_lesson", args=[self.course.slug, self.lesson_1.pk])
        locked_url = reverse("course_lesson", args=[self.course.slug, self.lesson_2.pk])

        self.assertEqual(self.client.get(preview_url).status_code, 200)
        self.assertEqual(self.client.get(locked_url).status_code, 302)

        self.client.force_login(self.student)
        resp = self.client.get(locked_url)
        self.assertRedirects(resp, reverse("course_detail", args=[self.course.slug]))

    def test_enroll_and_complete_lessons_updates_progress(self):
        self.client.force_login(self.student)
        enroll_resp = self.client.post(reverse("course_enroll", args=[self.course.slug]))
        self.assertRedirects(enroll_resp, reverse("course_detail", args=[self.course.slug]))

        lesson_1_url = reverse("course_lesson", args=[self.course.slug, self.lesson_1.pk])
        lesson_2_url = reverse("course_lesson", args=[self.course.slug, self.lesson_2.pk])

        self.assertContains(self.client.get(lesson_1_url), "First lesson body.")
        self.assertContains(self.client.get(lesson_2_url), "Second lesson body.")

        resp_next = self.client.post(lesson_1_url, {"action": "complete_and_next"})
        self.assertRedirects(resp_next, lesson_2_url)

        enrollment = Enrollment.objects.get(student=self.student, course=self.course)
        self.assertEqual(enrollment.progress, 50)
        self.assertFalse(enrollment.completed)

        self.client.post(lesson_2_url)
        enrollment.refresh_from_db()
        self.assertEqual(enrollment.progress, 100)
        self.assertTrue(enrollment.completed)
        self.assertEqual(
            LessonProgress.objects.filter(student=self.student, lesson__course=self.course).count(),
            2,
        )
        self.assertEqual(
            LearningActivity.objects.filter(user=self.student, activity_type="lesson").count(),
            2,
        )

    def test_seed_demo_creates_lessons_for_courses(self):
        call_command("seed_demo")
        for slug in ["python-foundations", "web-development-essentials", "data-structures"]:
            course = Course.objects.get(slug=slug)
            self.assertGreaterEqual(course.lessons.count(), 12)
            for lesson in course.lessons.all():
                self.assertIn("## ", lesson.content)

    def test_render_lesson_escapes_html_and_formats_blocks(self):
        from courses.templatetags.course_extras import render_lesson

        rendered = render_lesson("## Intro\nUse `<script>alert(1)</script>`\n- Item one\n```python\nx = 1\n```")
        self.assertIn("<h3>Intro</h3>", rendered)
        self.assertIn("<code>&lt;script&gt;alert(1)&lt;/script&gt;</code>", rendered)
        self.assertIn("<ul><li>Item one</li></ul>", rendered)
        self.assertIn("<pre><code>x = 1</code></pre>", rendered)

    def test_duplicate_enrollment_is_idempotent_and_unpublished_returns_404(self):
        self.client.force_login(self.student)
        enroll_url = reverse("course_enroll", args=[self.course.slug])
        self.client.post(enroll_url)
        self.client.post(enroll_url)
        self.assertEqual(Enrollment.objects.filter(student=self.student, course=self.course).count(), 1)

        hidden = Course.objects.create(
            title="Draft", slug="draft-course", description="Hidden", instructor=self.instructor, is_published=False
        )
        self.assertEqual(self.client.get(reverse("course_detail", args=[hidden.slug])).status_code, 404)
