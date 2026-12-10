from django.contrib import admin
from .models import Discussion, Comment


@admin.register(Discussion)
class DiscussionAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "topic", "is_pinned", "created_at")
    list_filter = ("topic", "is_pinned")
    search_fields = ("title", "body")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("discussion", "author", "created_at")
    search_fields = ("body", "author__username")
