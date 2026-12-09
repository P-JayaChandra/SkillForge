from django.conf import settings
from django.db import models
class CareerProfile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); headline=models.CharField(max_length=180,blank=True)
    summary=models.TextField(blank=True); skills=models.TextField(blank=True,help_text="Separate skills with commas")
    education=models.TextField(blank=True); projects=models.TextField(blank=True); target_role=models.CharField(max_length=120,blank=True)
    updated_at=models.DateTimeField(auto_now=True)
class InterviewQuestion(models.Model):
    CATEGORY=[("python","Python"),("sql","SQL"),("web","Web Development"),("aptitude","Aptitude"),("hr","HR")]
    category=models.CharField(max_length=20,choices=CATEGORY); prompt=models.TextField(); sample_answer=models.TextField(blank=True)
    difficulty=models.CharField(max_length=20,default="beginner")
