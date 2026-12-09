from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Certificate
@login_required
def index(request):
    qs=Certificate.objects.all()
    if hasattr(Certificate, "owner_id"): qs=qs.filter(owner=request.user)
    elif hasattr(Certificate, "user_id"): qs=qs.filter(user=request.user)
    elif hasattr(Certificate, "student_id"): qs=qs.filter(student=request.user)
    elif hasattr(Certificate, "instructor_id"): qs=qs.filter(instructor=request.user)
    elif hasattr(Certificate, "author_id"): qs=qs.filter(author=request.user)
    return render(request,"modules/certificates.html",{"items":qs[:100]})
