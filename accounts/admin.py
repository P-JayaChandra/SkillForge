from django.contrib import admin
from .models import AccountProfile


@admin.register(AccountProfile)
class AccountProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "role", "preferred_language", "created_at")
    list_filter = ("role", "preferred_language")
    search_fields = ("user__username", "display_name")
