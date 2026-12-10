from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from courses.models import Course
from .models import Assignment, AssignmentSubmission


class InstructorTests(TestCase):
    def setUp(self):
        self.instructor = User.objects.create_user(username="teach", password="Password123!")
        self.student = User.objects.create_user(username="stud", password="Password123!")
        self.course = Course.objects.create(
            title="Course A", slug="course-a", description="Desc", instructor=self.instructor, is_published=True
        )

    def test_instructor_assignments_and_submissions(self):
        assignment = Assignment.objects.create(
            course=self.course, instructor=self.instructor, title="Week 1 Task", instructions="Build it."
        )
        AssignmentSubmission.objects.create(assignment=assignment, student=self.student, response="Done")
        self.client.force_login(self.instructor)
        resp = self.client.get(reverse("instructor"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Week 1 Task")
