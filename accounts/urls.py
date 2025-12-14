from django.urls import path
from .views import signup_view, login_view, logout_view, home_view

app_name = 'accounts'  # Optional but good for namespacing

urlpatterns = [
    path('', home_view, name='home'),            # Home page
    path('signup/', signup_view, name='signup'), # Signup page
    path('login/', login_view, name='login'),    # Login page
    path('logout/', logout_view, name='logout'), # Logout
]
