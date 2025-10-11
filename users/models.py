from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    ROLE_CHOICES = {
        'Collector' : 'Defense_Collector',
        'General' : 'Offensive_General',
        'Discoverer' : 'Polyvalent_Discoverer',
    }

    role = models.CharField(choices=ROLE_CHOICES)

    def __str__(self):
        return f"{self.user.first_name}-{self.role}"