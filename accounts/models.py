from django.conf import settings
from django.db import models
class AccountProfile(models.Model):
    ROLE_CHOICES = [("student","Student"),("instructor","Instructor"),("moderator","Moderator")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="skillforge_profile")
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default="student")
    display_name = models.CharField(max_length=120,blank=True)
    bio = models.TextField(blank=True)
    learning_goal = models.CharField(max_length=200,blank=True)
    avatar = models.ImageField(upload_to="avatars/",blank=True,null=True)
    preferred_language = models.CharField(max_length=30,default="Python")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.display_name or self.user.username
