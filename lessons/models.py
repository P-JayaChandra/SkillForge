from django.db import models
from courses.models import Course
class Lesson(models.Model):
    course=models.ForeignKey(Course,on_delete=models.CASCADE,related_name="lessons")
    title=models.CharField(max_length=180); content=models.TextField(); order=models.PositiveIntegerField(default=1)
    estimated_minutes=models.PositiveIntegerField(default=15); is_preview=models.BooleanField(default=False)
    class Meta: ordering=["order"]
    def __str__(self): return self.title
class LessonProgress(models.Model):
    from django.conf import settings
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    lesson=models.ForeignKey(Lesson,on_delete=models.CASCADE); completed_at=models.DateTimeField(auto_now_add=True)
    class Meta: unique_together=("student","lesson")
