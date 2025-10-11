from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Planets(models.Model):
    name = models.CharField(max_length=25)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    facilities = models.JSONField(default=dict)
    supplies = models.JSONField(default=dict)
    resources = models.JSONField(default=dict)
    shipyard = models.JSONField(default=dict)
    defense = models.JSONField(default=dict)

    def __str__(self):
        return f"{self.user.first_name}-{self.name}"