from django.contrib.auth.decorators import login_required
from django.shortcuts import render,get_object_or_404,redirect
from django.contrib import messages
from .models import Challenge,Submission
from analytics.models import LearningActivity

def index(request): return render(request,"modules/challenges.html",{"items":Challenge.objects.filter(is_published=True)})
@login_required
def detail(request,slug):
    challenge=get_object_or_404(Challenge,slug=slug,is_published=True)
    if request.method=="POST":
        code=request.POST.get("source_code","")[:30000]
        if not code.strip(): messages.error(request,"Enter code before submitting.")
        else:
            # Deliberately stores submissions only. Never executes untrusted code in the Django web process.
            Submission.objects.create(student=request.user,challenge=challenge,source_code=code,language=request.POST.get("language","python"),result="stored_for_review",feedback="Submission saved. Execution requires a separately isolated code-runner service.")
            LearningActivity.objects.create(user=request.user,activity_type="challenge",details=f"Submitted: {challenge.title}")
            messages.success(request,"Your submission was saved safely.")
        return redirect("challenge_detail",slug=slug)
    return render(request,"modules/challenge_detail.html",{"challenge":challenge,"submissions":Submission.objects.filter(student=request.user,challenge=challenge)[:5]})
