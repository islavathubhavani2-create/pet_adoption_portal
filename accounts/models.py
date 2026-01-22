from django.db import models
from django.contrib.auth.models import AbstractUser

# ✅ Custom User
from django.contrib.auth.models import AbstractUser
from django.db import models



class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    is_admin = models.BooleanField(default=False)

# ✅ Pet Model
class Pet(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('AVAILABLE', 'Available'),
        ('ADOPTED', 'Adopted'),
        ('LOST', 'Lost'),
        ('FOUND', 'Found'),
    ]

    name = models.CharField(max_length=100)
    pet_type = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    image = models.ImageField(upload_to='pet_images/', null=True, blank=True)
    owner = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE)

    def __str__(self):
        return self.name

# ✅ Adoption Request
class AdoptionRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE)
    user = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

# ✅ Notification
class Notification(models.Model):
    user = models.ForeignKey('accounts.CustomUser', on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
