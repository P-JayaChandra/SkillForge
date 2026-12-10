from django.contrib import admin
from .models import Assessment, Question, QuizAttempt


@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ("title", "duration_minutes", "is_published", "created_at")
    list_filter = ("is_published",)
    search_fields = ("title",)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("assessment", "correct_option", "prompt")
    list_filter = ("assessment", "correct_option")


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ("student", "assessment", "score", "total", "started_at")
    list_filter = ("assessment",)
