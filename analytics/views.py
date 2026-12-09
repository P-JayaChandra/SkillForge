from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import LearningActivity
@login_required
def index(request):
    qs=LearningActivity.objects.all()
    if hasattr(LearningActivity, "owner_id"): qs=qs.filter(owner=request.user)
    elif hasattr(LearningActivity, "user_id"): qs=qs.filter(user=request.user)
    elif hasattr(LearningActivity, "student_id"): qs=qs.filter(student=request.user)
    elif hasattr(LearningActivity, "instructor_id"): qs=qs.filter(instructor=request.user)
    elif hasattr(LearningActivity, "author_id"): qs=qs.filter(author=request.user)
    return render(request,"modules/analytics.html",{"items":qs[:100]})
