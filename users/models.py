from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    CLIENT = 'CL'
    COUNSELOR = 'CO'
    ADMIN = 'AD'
    
    ROLE_CHOICES = [
        (CLIENT, 'Client'),
        (COUNSELOR, 'Counselor'),
        (ADMIN, 'Administrator'),
    ]
    
    role = models.CharField(
        max_length=2,
        choices=ROLE_CHOICES,
        default=CLIENT,
    )
    
    def is_client(self):
        return self.role == self.CLIENT
    
    def is_counselor(self):
        return self.role == self.COUNSELOR
    
    def is_admin(self):
        return self.role == self.ADMIN
