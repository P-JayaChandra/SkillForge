from django.conf import settings
from django.db import models
from courses.models import Course
class Assignment(models.Model):
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name="assignments"); instructor=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    title=models.CharField(max_length=180); instructions=models.TextField(); due_date=models.DateTimeField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.title
class AssignmentSubmission(models.Model):
    assignment=models.ForeignKey(Assignment,on_delete=models.CASCADE,related_name="submissions")
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); response=models.TextField()
    grade=models.DecimalField(max_digits=5,decimal_places=2,null=True,blank=True); feedback=models.TextField(blank=True)
    submitted_at=models.DateTimeField(auto_now_add=True)
