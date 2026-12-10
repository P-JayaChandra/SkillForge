"""Instructor assignments and graded student submissions."""

from django.apps import AppConfig


class InstructorConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "instructor"
