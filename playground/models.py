from django.conf import settings
from django.db import models
class CodeSnippet(models.Model):
    LANGUAGES=[("python","Python"),("javascript","JavaScript"),("java","Java"),("cpp","C++")]
    owner=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="snippets")
    title=models.CharField(max_length=160); language=models.CharField(max_length=20,choices=LANGUAGES,default="python")
    source_code=models.TextField(); is_public=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    def __str__(self): return self.title
