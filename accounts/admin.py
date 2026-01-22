from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser

    list_display = ('id', 'username', 'email', 'get_fullname', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('id',)

    fieldsets = UserAdmin.fieldsets + (
        (None, {"fields": ("first_name", "last_name")}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("first_name", "last_name")}),
    )

    def get_fullname(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    get_fullname.short_description = "Full Name"
