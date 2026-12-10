"""Course catalogue, enrollments, lesson reader, and progress sync."""

from django.apps import AppConfig


class CoursesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "courses"
