from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from core import views
urlpatterns = [
    path("admin/", admin.site.urls), path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("accounts/register/", views.register, name="register"),
    path("accounts/profile/", views.profile, name="profile"),
    path("courses/", include("courses.urls")),
    path("lessons/", include("lessons.urls")),
    path("playground/", include("playground.urls")),
    path("challenges/", include("challenges.urls")),
    path("assessments/", include("assessments.urls")),
    path("achievements/", include("gamification.urls")),
    path("activity/", include("analytics.urls")),
    path("community/", include("community.urls")),
    path("certificates/", include("certificates.urls")),
    path("instructor/", include("instructor.urls")),
    path("career/", include("career.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
