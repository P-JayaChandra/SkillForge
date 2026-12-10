from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Assessment, Question, QuizAttempt


class AssessmentsTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="quizzer", password="Password123!")
        self.assessment = Assessment.objects.create(title="Basics Quiz", is_published=True)
        self.question = Question.objects.create(
            assessment=self.assessment,
            prompt="2 + 2?",
            option_a="3",
            option_b="4",
            correct_option="B",
        )

    def test_take_assessment_scores_attempt(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse("assessments")).status_code, 200)
        resp = self.client.post(
            reverse("take_assessment", args=[self.assessment.pk]),
            {f"q_{self.question.pk}": "B"},
        )
        self.assertRedirects(resp, reverse("assessments"))
        attempt = QuizAttempt.objects.get(student=self.user, assessment=self.assessment)
        self.assertEqual((attempt.score, attempt.total), (1, 1))
