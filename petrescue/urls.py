from django.contrib import admin
from django.urls import path, include
from accounts.views import home_view
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home Page
    path('', home_view, name='home'),

    # Accounts pages (signup/login)
    path('', include('accounts.urls')),

    # Pets pages
    path('pets/', include('pets.urls')),
]

# ✅ IMPORTANT: This is REQUIRED to show uploaded images
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
