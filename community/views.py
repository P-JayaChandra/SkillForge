from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import Discussion,Comment
@login_required
def index(request):
    if request.method=="POST":
        title=request.POST.get("title","").strip(); body=request.POST.get("body","").strip()
        if title and body: Discussion.objects.create(author=request.user,title=title[:180],body=body[:10000],topic=request.POST.get("topic","General")[:80]); messages.success(request,"Discussion published.")
        return redirect("community")
    return render(request,"modules/community.html",{"items":Discussion.objects.select_related("author")[:50]})
@login_required
def detail(request,pk):
    item=get_object_or_404(Discussion,pk=pk)
    if request.method=="POST":
        body=request.POST.get("body","").strip()
        if body: Comment.objects.create(discussion=item,author=request.user,body=body[:5000])
        return redirect("discussion_detail",pk=pk)
    return render(request,"modules/discussion_detail.html",{"item":item,"comments":item.comments.select_related("author")})
