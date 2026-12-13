from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    class Language(models.TextChoices):
        UZ = 'uz', 'Uzbek'
        RU = 'ru', 'Russian'
        EN = 'en', 'English'

    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    telegram_id = models.BigIntegerField(unique=True)
    language = models.CharField(choices=Language.choices, default=Language.UZ, max_length=2)

    def __str__(self):
        return self.full_name