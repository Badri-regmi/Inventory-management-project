from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser
from django.core.mail import send_mail
from django.conf import settings
import uuid
from django.utils.crypto import get_random_string
from django.utils import timezone

class CustomUser(AbstractUser):
    username = models.CharField(max_length=255)
    email = models.EmailField(max_length=255, db_index=True)
    login_token = models.CharField(max_length=255, blank=True, null=True)
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=225)
    date_joined = models.DateTimeField(auto_now_add=True)
   


    is_authenticated = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)
    is_employee =models.BooleanField(default=False)
    is_manager =models.BooleanField(default=False)
 
    groups = models.ManyToManyField(
        'auth.Group',
        related_name=None,
        blank=True,
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name=None,
        blank=True,

    )
    def __str__(self):
        return self.username
    


class PasswordResetRequest(models.Model):
    user =models.ForeignKey('CustomUser', on_delete=models.CASCADE)
    email = models.EmailField()
    token = models.CharField(max_length=128, unique=True, default=get_random_string(128), editable=False)
    created_at =models.DateTimeField(auto_now_add=True)


    TOKEN_VALIDITY_PERIOD = timezone.timedelta(hours=1)


    def is_valid(self):
            return timezone.now() <= self.created_at + self.TOKEN_VALIDITY_PERIOD
        
    def send_reset_email(self):
            reset_link = f"http://localhost:8000/reset_password/{self.token}/"
            send_mail(
                'password Reset Request',
                f'click the link to reset your password:{reset_link}',
                settings.DEFAULT_FROM_EMAIL,
                [self.email],
                fail_silently=False
            )
