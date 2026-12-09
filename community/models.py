from django.conf import settings
from django.db import models
class Discussion(models.Model):
    author=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); title=models.CharField(max_length=180)
    body=models.TextField(); topic=models.CharField(max_length=80,default="General"); is_pinned=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=["-is_pinned","-created_at"]
class Comment(models.Model):
    discussion=models.ForeignKey(Discussion,on_delete=models.CASCADE,related_name="comments")
    author=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); body=models.TextField()
    created_at=models.DateTimeField(auto_now_add=True)
