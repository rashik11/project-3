from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    rgb_pattern = models.CharField(max_length=255, blank=True, help_text='Comma-separated colors, e.g. #ff0000,#00ff00')
    image_sequence = models.CharField(max_length=255, blank=True, help_text='Comma-separated image indices, e.g. 3,1,4')
    failed_login_attempts = models.IntegerField(default=0)
    last_failed_at = models.DateTimeField(null=True, blank=True)
