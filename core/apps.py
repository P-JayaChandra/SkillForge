"""Shared landing, dashboard, registration, audit events, and seed commands."""

from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "core"
