# users/models.py
from django.db import models
from django.conf import settings
from decimal import Decimal

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    points = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'), verbose_name="点数")

    def __str__(self):
        return f"{self.user.username}'s Profile"