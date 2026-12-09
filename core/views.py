from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.shortcuts import render, redirect
from django.utils import timezone
from django.db.models import Count
from django.contrib.auth.models import User
from .forms import RegistrationForm
from .models import AuditEvent
from courses.models import Course, Enrollment
from challenges.models import Challenge, Submission
from assessments.models import Assessment, QuizAttempt
from gamification.models import Achievement, UserAchievement
from analytics.models import LearningActivity

def home(request):
    stats = {"courses": Course.objects.filter(is_published=True).count(), "challenges": Challenge.objects.filter(is_published=True).count(), "learners": User.objects.count()}
    return render(request, "core/home.html", {"stats": stats})

@login_required
def dashboard(request):
    user = request.user
    context = {
        "enrollments": Enrollment.objects.filter(student=user).select_related("course")[:6],
        "recent_submissions": Submission.objects.filter(student=user).select_related("challenge")[:5],
        "recent_activity": LearningActivity.objects.filter(user=user)[:8],
        "earned": UserAchievement.objects.filter(user=user).select_related("achievement").count(),
        "xp": UserAchievement.objects.filter(user=user).aggregate(total=Count("id"))["total"] * 25,
        "course_count": Enrollment.objects.filter(student=user).count(),
        "challenge_count": Submission.objects.filter(student=user, is_correct=True).count(),
    }
    return render(request, "core/dashboard.html", context)

def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(); login(request, user)
            AuditEvent.objects.create(actor=user, action="account.registered")
            messages.success(request, "Welcome to SkillForge. Your account is ready.")
            return redirect("dashboard")
    else: form = RegistrationForm()
    return render(request, "registration/register.html", {"form": form})

@login_required
def profile(request):
    from accounts.models import AccountProfile
    profile, _ = AccountProfile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        profile.display_name = request.POST.get("display_name", "")[:120]
        profile.bio = request.POST.get("bio", "")[:2000]
        profile.learning_goal = request.POST.get("learning_goal", "")[:200]
        profile.save(); messages.success(request, "Profile updated.")
        return redirect("profile")
    return render(request, "core/profile.html", {"profile": profile})
