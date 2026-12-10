from django.contrib import admin
from .models import Course, Enrollment


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "level", "instructor", "estimated_hours", "is_published")
    list_filter = ("level", "category", "is_published")
    search_fields = ("title", "description")


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "progress", "completed", "enrolled_at")
    list_filter = ("completed", "course")
    search_fields = ("student__username", "course__title")
