from django.contrib import admin
from .models import Challenge, Submission


@admin.register(Challenge)
class ChallengeAdmin(admin.ModelAdmin):
    list_display = ("title", "difficulty", "topic", "points", "is_published")
    list_filter = ("difficulty", "is_published")
    search_fields = ("title", "topic")


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ("challenge", "student", "language", "result", "is_correct", "submitted_at")
    list_filter = ("language", "is_correct")
