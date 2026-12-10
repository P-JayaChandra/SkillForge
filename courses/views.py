from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import redirect_to_login
from django.contrib import messages
from django.db.models import Count
from django.shortcuts import render, get_object_or_404, redirect
from .models import Course, Enrollment
from lessons.models import Lesson, LessonProgress
from analytics.models import LearningActivity


def _sync_enrollment_progress(enrollment):
    """Recalculate enrollment percentage and completion status from completed lessons."""
    total_lessons = enrollment.course.lessons.count()
    completed_count = LessonProgress.objects.filter(
        student=enrollment.student, lesson__course=enrollment.course
    ).count()
    enrollment.progress = round((completed_count / total_lessons) * 100) if total_lessons else 0
    enrollment.completed = total_lessons > 0 and completed_count >= total_lessons
    enrollment.save(update_fields=["progress", "completed"])


def index(request):
    courses_qs = (
        Course.objects.filter(is_published=True)
        .select_related("instructor")
        .annotate(lesson_count=Count("lessons"))
    )
    enrolled_ids = set()
    if request.user.is_authenticated:
        enrolled_ids = set(
            Enrollment.objects.filter(student=request.user).values_list("course_id", flat=True)
        )
    return render(
        request,
        "modules/courses.html",
        {"items": courses_qs, "enrolled_ids": enrolled_ids},
    )


def detail(request, slug):
    course = get_object_or_404(Course, slug=slug, is_published=True)
    lessons = list(course.lessons.all())
    enrollment = None
    completed_ids = set()
    if request.user.is_authenticated:
        enrollment = Enrollment.objects.filter(student=request.user, course=course).first()
        if enrollment:
            completed_ids = set(
                LessonProgress.objects.filter(
                    student=request.user, lesson__course=course
                ).values_list("lesson_id", flat=True)
            )
    next_lesson = next(
        (item for item in lessons if item.pk not in completed_ids),
        lessons[0] if lessons else None,
    )
    return render(
        request,
        "modules/course_detail.html",
        {
            "course": course,
            "enrollment": enrollment,
            "enrolled": enrollment is not None,
            "lessons": lessons,
            "completed_ids": completed_ids,
            "completed_count": len(completed_ids),
            "total_lessons": len(lessons),
            "next_lesson": next_lesson,
        },
    )


@login_required
def enroll(request, slug):
    course = get_object_or_404(Course, slug=slug, is_published=True)
    _, created = Enrollment.objects.get_or_create(student=request.user, course=course)
    if created:
        LearningActivity.objects.create(
            user=request.user,
            activity_type="course",
            details=f"Enrolled in: {course.title}",
        )
    messages.success(request, "You are enrolled in this course.")
    return redirect("course_detail", slug=slug)


def lesson_detail(request, slug, lesson_id):
    """Display a course lesson for enrolled learners (or preview lessons) and record completion."""
    course = get_object_or_404(Course, slug=slug, is_published=True)
    lesson = get_object_or_404(Lesson, pk=lesson_id, course=course)
    enrollment = (
        Enrollment.objects.filter(student=request.user, course=course).first()
        if request.user.is_authenticated
        else None
    )

    if not enrollment and not lesson.is_preview:
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())
        messages.info(request, "Enroll in this course to access all lessons.")
        return redirect("course_detail", slug=slug)

    lessons = list(course.lessons.all())
    idx = next((i for i, item in enumerate(lessons) if item.pk == lesson.pk), 0)
    prev_lesson = lessons[idx - 1] if idx > 0 else None
    next_lesson = lessons[idx + 1] if idx + 1 < len(lessons) else None

    if request.method == "POST":
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())
        if not enrollment:
            messages.info(request, "Enroll in this course to track your lesson progress.")
            return redirect("course_detail", slug=slug)

        _, created = LessonProgress.objects.get_or_create(
            student=request.user, lesson=lesson
        )
        _sync_enrollment_progress(enrollment)
        if created:
            LearningActivity.objects.create(
                user=request.user,
                activity_type="lesson",
                details=f"Completed: {course.title} — {lesson.title}",
                duration_minutes=lesson.estimated_minutes,
                points=10,
            )
            messages.success(
                request,
                f"Completed \"{lesson.title}\". Course progress: {enrollment.progress}%.",
            )
        else:
            messages.info(request, f"\"{lesson.title}\" is already completed.")

        if request.POST.get("action") == "complete_and_next" and next_lesson:
            return redirect("course_lesson", slug=slug, lesson_id=next_lesson.pk)
        return redirect("course_lesson", slug=slug, lesson_id=lesson.pk)

    completed_ids = (
        set(
            LessonProgress.objects.filter(
                student=request.user, lesson__course=course
            ).values_list("lesson_id", flat=True)
        )
        if request.user.is_authenticated
        else set()
    )
    return render(
        request,
        "modules/course_lesson.html",
        {
            "course": course,
            "lesson": lesson,
            "lessons": lessons,
            "enrollment": enrollment,
            "enrolled": enrollment is not None,
            "completed_ids": completed_ids,
            "is_completed": lesson.pk in completed_ids,
            "prev_lesson": prev_lesson,
            "next_lesson": next_lesson,
            "lesson_number": idx + 1,
            "total_lessons": len(lessons),
            "completed_count": len(completed_ids),
        },
    )
