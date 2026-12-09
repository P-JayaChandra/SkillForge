from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Assignment
@login_required
def index(request):
    qs=Assignment.objects.all()
    if hasattr(Assignment, "owner_id"): qs=qs.filter(owner=request.user)
    elif hasattr(Assignment, "user_id"): qs=qs.filter(user=request.user)
    elif hasattr(Assignment, "student_id"): qs=qs.filter(student=request.user)
    elif hasattr(Assignment, "instructor_id"): qs=qs.filter(instructor=request.user)
    elif hasattr(Assignment, "author_id"): qs=qs.filter(author=request.user)
    return render(request,"modules/instructor.html",{"items":qs[:100]})
