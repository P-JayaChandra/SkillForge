from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from courses.models import Enrollment
from .models import Lesson, LessonProgress


@login_required
def index(request):
    enrolled_course_ids = set(
        Enrollment.objects.filter(student=request.user).values_list("course_id", flat=True)
    )
    completed_ids = set(
        LessonProgress.objects.filter(student=request.user).values_list("lesson_id", flat=True)
    )
    qs = Lesson.objects.filter(course__is_published=True).select_related("course")
    return render(
        request,
        "modules/lessons.html",
        {
            "items": qs[:100],
            "enrolled_course_ids": enrolled_course_ids,
            "completed_ids": completed_ids,
        },
    )
