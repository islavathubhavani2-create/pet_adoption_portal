from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser

    # Display these fields in the user list
    list_display = ('id', 'username', 'email', 'fullname', 'is_staff', 'is_active')
    
    # Add filters in the right sidebar
    list_filter = ('is_staff', 'is_active')
    
    # Fields you can search for
    search_fields = ('username', 'email', 'fullname')
    
    # Default ordering
    ordering = ('id',)

    # Fields to show in the detail/edit page
    fieldsets = UserAdmin.fieldsets + (
        (None, {"fields": ("fullname",)}),
    )

    # Fields to show in the add page
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("fullname",)}),
    )

# Register CustomUser with the admin
admin.site.register(CustomUser, CustomUserAdmin)
