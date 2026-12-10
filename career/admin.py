from django.contrib import admin
from .models import CareerProfile, InterviewQuestion


@admin.register(CareerProfile)
class CareerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "target_role", "headline", "updated_at")
    search_fields = ("user__username", "target_role", "skills")


@admin.register(InterviewQuestion)
class InterviewQuestionAdmin(admin.ModelAdmin):
    list_display = ("category", "difficulty", "prompt")
    list_filter = ("category", "difficulty")
