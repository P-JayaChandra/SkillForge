from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import CodeSnippet
@login_required
def index(request):
    if request.method=="POST":
        title=request.POST.get("title","Untitled")[:160]; source=request.POST.get("source_code","")[:50000]
        if source.strip(): CodeSnippet.objects.create(owner=request.user,title=title,language=request.POST.get("language","python"),source_code=source); messages.success(request,"Snippet saved.")
        return redirect("playground")
    return render(request,"modules/playground.html",{"snippets":CodeSnippet.objects.filter(owner=request.user)})
@login_required
def delete(request,pk):
    snippet=get_object_or_404(CodeSnippet,pk=pk,owner=request.user)
    if request.method=="POST": snippet.delete(); messages.success(request,"Snippet deleted.")
    return redirect("playground")
