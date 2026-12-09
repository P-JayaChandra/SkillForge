from django.conf import settings
from django.db import models
class Challenge(models.Model):
    DIFFICULTIES=[("easy","Easy"),("medium","Medium"),("hard","Hard")]
    title=models.CharField(max_length=180); slug=models.SlugField(unique=True); statement=models.TextField()
    difficulty=models.CharField(max_length=12,choices=DIFFICULTIES,default="easy"); topic=models.CharField(max_length=80,default="Basics")
    sample_input=models.TextField(blank=True); sample_output=models.TextField(blank=True); points=models.PositiveIntegerField(default=10)
    is_published=models.BooleanField(default=True); created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
class Submission(models.Model):
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); challenge=models.ForeignKey(Challenge,on_delete=models.CASCADE)
    language=models.CharField(max_length=20,default="python"); source_code=models.TextField(); result=models.CharField(max_length=30,default="submitted")
    is_correct=models.BooleanField(default=False); feedback=models.TextField(blank=True); submitted_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["-submitted_at"]
