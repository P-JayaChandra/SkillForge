from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import AccountProfile
@login_required
def index(request):
    qs=AccountProfile.objects.all()
    if hasattr(AccountProfile, "owner_id"): qs=qs.filter(owner=request.user)
    elif hasattr(AccountProfile, "user_id"): qs=qs.filter(user=request.user)
    elif hasattr(AccountProfile, "student_id"): qs=qs.filter(student=request.user)
    elif hasattr(AccountProfile, "instructor_id"): qs=qs.filter(instructor=request.user)
    elif hasattr(AccountProfile, "author_id"): qs=qs.filter(author=request.user)
    return render(request,"modules/accounts.html",{"items":qs[:100]})
