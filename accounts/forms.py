from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    fullname = forms.CharField(max_length=200, required=True)

    class Meta:
        model = CustomUser
        fields = ('username', 'fullname', 'email', 'password1', 'password2')
