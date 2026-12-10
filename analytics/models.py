from django.conf import settings
from django.db import models
class LearningActivity(models.Model):
    TYPES=[("lesson","Lesson"),("challenge","Challenge"),("quiz","Quiz"),("login","Login"),("course","Course")]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="learning_activities")
    activity_type=models.CharField(max_length=20,choices=TYPES); details=models.CharField(max_length=240,blank=True)
    duration_minutes=models.PositiveIntegerField(default=0); points=models.PositiveIntegerField(default=0)
    occurred_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["-occurred_at"]
    def __str__(self):
        return f"{self.get_activity_type_display()}: {self.details}" if self.details else self.get_activity_type_display()
