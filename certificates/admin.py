from django.contrib import admin
from .models import Certificate


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("certificate_code", "student", "course", "title", "issued_at")
    search_fields = ("certificate_code", "student__username", "title")
