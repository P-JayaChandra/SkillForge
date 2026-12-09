from django.conf import settings
from django.db import models
class Assessment(models.Model):
    title=models.CharField(max_length=180); instructions=models.TextField(blank=True); duration_minutes=models.PositiveIntegerField(default=20)
    is_published=models.BooleanField(default=False); created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
class Question(models.Model):
    assessment=models.ForeignKey(Assessment,on_delete=models.CASCADE,related_name="questions")
    prompt=models.TextField(); option_a=models.CharField(max_length=300); option_b=models.CharField(max_length=300)
    option_c=models.CharField(max_length=300,blank=True); option_d=models.CharField(max_length=300,blank=True)
    correct_option=models.CharField(max_length=1,choices=[("A","A"),("B","B"),("C","C"),("D","D")]); explanation=models.TextField(blank=True)
class QuizAttempt(models.Model):
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); assessment=models.ForeignKey(Assessment,on_delete=models.CASCADE)
    score=models.PositiveIntegerField(default=0); total=models.PositiveIntegerField(default=0); started_at=models.DateTimeField(auto_now_add=True)
    completed_at=models.DateTimeField(null=True,blank=True)
