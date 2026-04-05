from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.


class User(AbstractUser):
    ROLE_CHOICES=(
        ("buyer","buyer"),
        ("seller","seller")
    )
    user_type=models.CharField(max_length=20,choices=ROLE_CHOICES)
    email=models.EmailField(unique=True)
    #USERNAME_FIELD='email'
    REQUIRED_FIELDS=[email]
    def __str__(self):
        return self.email