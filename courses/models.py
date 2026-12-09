from django.conf import settings
from django.db import models
class Course(models.Model):
    LEVELS=[("beginner","Beginner"),("intermediate","Intermediate"),("advanced","Advanced")]
    title=models.CharField(max_length=180); slug=models.SlugField(unique=True); description=models.TextField()
    category=models.CharField(max_length=80,default="Programming"); level=models.CharField(max_length=20,choices=LEVELS,default="beginner")
    instructor=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="created_courses")
    estimated_hours=models.PositiveIntegerField(default=1); is_published=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=["-created_at"]
    def __str__(self): return self.title
class Enrollment(models.Model):
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name="enrollments")
    enrolled_at=models.DateTimeField(auto_now_add=True); progress=models.PositiveSmallIntegerField(default=0); completed=models.BooleanField(default=False)
    class Meta: unique_together=("student","course")
    def __str__(self): return f"{self.student} → {self.course}"
