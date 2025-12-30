from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    Role_Choices = [
        ('user', 'User'),
        ('admin', 'Admin'),
        ('staff', 'Staff')
    ]

    role = models.CharField(max_length=10, choices=Role_Choices, default='user')

    def __str__(self):
        return self.username
    
