from django.contrib import admin
from .models import Lesson, LessonProgress


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("order", "title", "course", "estimated_minutes", "is_preview")
    list_filter = ("course", "is_preview")
    search_fields = ("title", "content")


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ("student", "lesson", "completed_at")
    list_filter = ("lesson__course",)
    search_fields = ("student__username", "lesson__title")
