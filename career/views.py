from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import CareerProfile
@login_required
def index(request):
    qs=CareerProfile.objects.all()
    if hasattr(CareerProfile, "owner_id"): qs=qs.filter(owner=request.user)
    elif hasattr(CareerProfile, "user_id"): qs=qs.filter(user=request.user)
    elif hasattr(CareerProfile, "student_id"): qs=qs.filter(student=request.user)
    elif hasattr(CareerProfile, "instructor_id"): qs=qs.filter(instructor=request.user)
    elif hasattr(CareerProfile, "author_id"): qs=qs.filter(author=request.user)
    return render(request,"modules/career.html",{"items":qs[:100]})
