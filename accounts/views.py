from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth import get_user_model

# Get the custom user model
User = get_user_model()

# -------------------
# Home page view
# -------------------
def home_view(request):
    return render(request, 'home.html')


# -------------------
# Signup view
# -------------------
def signup_view(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            # Create new user using the custom user model
            User.objects.create_user(
                username=username,
                email=email,
                password=password,
                fullname=fullname  # Ensure this matches your CustomUser field
            )
            messages.success(request, "Account created successfully")
            return redirect('accounts:login')  # Use namespaced URL

    return render(request, 'accounts/signup.html')


# -------------------
# Login view
# -------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('accounts:home')  # Use namespaced URL
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'accounts/login.html')


# -------------------
# Logout view
# -------------------
def logout_view(request):
    logout(request)
    return redirect('accounts:home')
