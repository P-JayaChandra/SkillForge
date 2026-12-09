from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render,get_object_or_404,redirect
from django.utils.text import slugify
from .models import Course,Enrollment
from lessons.models import Lesson

def index(request): return render(request,"modules/courses.html",{"items":Course.objects.filter(is_published=True).select_related("instructor")})

def detail(request,slug):
    course=get_object_or_404(Course,slug=slug,is_published=True)
    enrolled=request.user.is_authenticated and Enrollment.objects.filter(student=request.user,course=course).exists()
    return render(request,"modules/course_detail.html",{"course":course,"enrolled":enrolled,"lessons":course.lessons.all()})
@login_required
def enroll(request,slug):
    course=get_object_or_404(Course,slug=slug,is_published=True)
    Enrollment.objects.get_or_create(student=request.user,course=course)
    messages.success(request,"You are enrolled in this course."); return redirect("course_detail",slug=slug)
