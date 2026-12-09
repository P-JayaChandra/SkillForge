from django.contrib.auth.decorators import login_required
from django.shortcuts import render,get_object_or_404,redirect
from django.contrib import messages
from .models import Assessment,Question,QuizAttempt
@login_required
def index(request): return render(request,"modules/assessments.html",{"items":Assessment.objects.filter(is_published=True)})
@login_required
def take(request,pk):
    assessment=get_object_or_404(Assessment,pk=pk,is_published=True); questions=assessment.questions.all()
    if request.method=="POST":
        score=0; total=questions.count()
        for question in questions:
            if request.POST.get(f"q_{question.pk}")==question.correct_option: score+=1
        attempt=QuizAttempt.objects.create(student=request.user,assessment=assessment,score=score,total=total)
        messages.success(request,f"Assessment submitted: {score} / {total} correct.")
        return redirect("assessments")
    return render(request,"modules/take_assessment.html",{"assessment":assessment,"questions":questions})
