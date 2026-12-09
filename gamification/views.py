from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Achievement
@login_required
def index(request):
    qs=Achievement.objects.all()
    if hasattr(Achievement, "owner_id"): qs=qs.filter(owner=request.user)
    elif hasattr(Achievement, "user_id"): qs=qs.filter(user=request.user)
    elif hasattr(Achievement, "student_id"): qs=qs.filter(student=request.user)
    elif hasattr(Achievement, "instructor_id"): qs=qs.filter(instructor=request.user)
    elif hasattr(Achievement, "author_id"): qs=qs.filter(author=request.user)
    return render(request,"modules/gamification.html",{"items":qs[:100]})
