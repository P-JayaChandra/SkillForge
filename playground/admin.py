from django.contrib import admin
from .models import CodeSnippet


@admin.register(CodeSnippet)
class CodeSnippetAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "language", "is_public", "updated_at")
    list_filter = ("language", "is_public")
    search_fields = ("title", "owner__username")
