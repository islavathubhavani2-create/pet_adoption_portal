from django.urls import path
from . import views

app_name = 'pets'

urlpatterns = [
    path('pets/', views.pet_list, name='pet_list'),
    path('pets/add/', views.add_pet, name='add_pet'),
    path('pets/edit/<int:pet_id>/', views.edit_pet, name='edit_pet'),
    path('pets/delete/<int:pet_id>/', views.delete_pet, name='delete_pet'),

    path('adoption/request/<int:pet_id>/', views.request_adoption, name='request_adoption'),
    path('adoption/requests/', views.adoption_requests, name='adoption_requests'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('update-status/<int:pet_id>/<str:status>/', views.update_pet_status, name='update_pet_status'),

    # Approve/Reject adoption requests
    path('adoption/approve/<int:req_id>/', views.approve_request, name='approve_request'),
    path('adoption/reject/<int:req_id>/', views.reject_request, name='reject_request'),
]
