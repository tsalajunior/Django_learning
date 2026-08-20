from django.contrib.auth.models import User
from django.db import models

# Create your models here.
class Message(models.Model):
    content = models.CharField(max_length=280)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    response_to = models.ForeignKey('self', on_delete=models.PROTECT, blank=True, null=True)