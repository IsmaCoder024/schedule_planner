from django.db import models
from django.contrib import auth
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

# Create your models here.


class User(AbstractUser):

    phone = models.CharField(max_length=10, unique=True, blank=True)
    email = models.EmailField(blank=True, unique=True)


class Account(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="account",
        null=True,
    )

    class Theme(models.TextChoices):
        DARK = "dark", "Dark"
        LIGHT = "light", "Light"

    class Timezone(models.TextChoices):
        EAT = "EAT", "East Africa Time"
        WAT = "WAT", "West Africa Time"
        CAT = "CAT", "Central Africa Time"
        GMT = "GMT", "Greenwich Mean Time"

    date_of_birth = models.DateField(blank=True, null=True)
    timezone = models.CharField(
        max_length=50, choices=Timezone.choices, default=Timezone.EAT
    )
    theme = models.CharField(max_length=10, choices=Theme.choices, default=Theme.LIGHT)

    def __str__(self):
        return (
            self.user.first_name + " " + self.user.last_name
            if self.user
            else self.theme
        )
