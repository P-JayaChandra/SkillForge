from django.conf import settings
from django.db import models
from courses.models import Course
import uuid
def generate_certificate_code(): return uuid.uuid4().hex[:16].upper()
class Certificate(models.Model):
    student=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE); course=models.ForeignKey(Course,on_delete=models.CASCADE)
    certificate_code=models.CharField(max_length=40,unique=True,default=generate_certificate_code)
    title=models.CharField(max_length=180); issued_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.certificate_code
