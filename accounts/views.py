from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required

from .forms import SignUpForm
from pets.models import Pet, AdoptionRequest, Notification

User = get_user_model()


# -------------------------
# Home View
# -------------------------
def home(request):
    unread_count = 0
    if request.user.is_authenticated:
        unread_count = Notification.objects.filter(
            user=request.user,
            is_read=False
        ).count()

    return render(request, 'accounts/home.html', {
        'unread_count': unread_count
    })


# -------------------------
# Signup View
# -------------------------
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully! You can now login.")
            return redirect('accounts:login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = SignUpForm()

    return render(request, 'accounts/signup.html', {'form': form})


# -------------------------
# Login View
# -------------------------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('accounts:home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'accounts/login.html')


# -------------------------
# Logout View
# -------------------------
def logout_view(request):
    logout(request)
    return redirect('accounts:home')


# -------------------------
# Admin Dashboard
# -------------------------
@login_required
def admin_dashboard(request):
    pets = Pet.objects.all()
    adoption_requests = AdoptionRequest.objects.all()
    notifications = Notification.objects.filter(
        user=request.user,
        is_read=False
    )

    return render(request, 'accounts/admin_dashboard.html', {
        'pets': pets,
        'adoption_requests': adoption_requests,
        'notifications': notifications,
    })


# =====================================================
# ✅ NEW: Notifications Detail View (ADDED ONLY)
# =====================================================
# -------------------------
# Notifications View
# -------------------------
# -------------------------
# Notifications View
# -------------------------
@login_required
def notifications_view(request):
    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    # mark as read
    notifications.update(is_read=True)

    return render(request, 'accounts/notification.html', {
        'notifications': notifications
    })


# -------------------------
# Clear All Notifications
# -------------------------
@login_required
def clear_notifications(request):
    Notification.objects.filter(user=request.user).delete()
    return redirect('accounts:notifications')


