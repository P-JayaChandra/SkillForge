from django.conf import settings
from django.db import models
class Achievement(models.Model):
    name=models.CharField(max_length=100,unique=True); description=models.TextField(); icon=models.CharField(max_length=40,default="🏆")
    xp_reward=models.PositiveIntegerField(default=25); requirement=models.CharField(max_length=120,blank=True)
    def __str__(self): return self.name
class UserAchievement(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); achievement=models.ForeignKey(Achievement,on_delete=models.CASCADE)
    earned_at=models.DateTimeField(auto_now_add=True)
    class Meta: unique_together=("user","achievement")
class XPTransaction(models.Model):
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); amount=models.IntegerField(); reason=models.CharField(max_length=160)
    created_at=models.DateTimeField(auto_now_add=True)
