from django.contrib import admin
from .models import Pet, Notification, AdoptionRequest

# Pet admin
@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'pet_type', 'status', 'owner', 'created_at']

# Notification admin
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'message', 'is_read', 'created_at']

# AdoptionRequest admin
@admin.register(AdoptionRequest)
class AdoptionRequestAdmin(admin.ModelAdmin):
    list_display = ['pet', 'requester', 'status', 'created_at']
