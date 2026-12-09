from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Lesson
@login_required
def index(request):
    qs=Lesson.objects.all()
    if hasattr(Lesson, "owner_id"): qs=qs.filter(owner=request.user)
    elif hasattr(Lesson, "user_id"): qs=qs.filter(user=request.user)
    elif hasattr(Lesson, "student_id"): qs=qs.filter(student=request.user)
    elif hasattr(Lesson, "instructor_id"): qs=qs.filter(instructor=request.user)
    elif hasattr(Lesson, "author_id"): qs=qs.filter(author=request.user)
    return render(request,"modules/lessons.html",{"items":qs[:100]})
