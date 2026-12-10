from django.contrib import admin
from .models import LearningActivity


@admin.register(LearningActivity)
class LearningActivityAdmin(admin.ModelAdmin):
    list_display = ("user", "activity_type", "details", "duration_minutes", "points", "occurred_at")
    list_filter = ("activity_type",)
    search_fields = ("user__username", "details")
