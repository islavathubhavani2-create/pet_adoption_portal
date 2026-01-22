from django.urls import path
from .views import (
    home,
    signup_view,
    login_view,
    logout_view,
    admin_dashboard,
    notifications_view,
    clear_notifications
)

app_name = 'accounts'

urlpatterns = [
    path('', home, name='home'),
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),

    path('notifications/', notifications_view, name='notifications'),
    path('notifications/clear/', clear_notifications, name='clear_notifications'),
]
