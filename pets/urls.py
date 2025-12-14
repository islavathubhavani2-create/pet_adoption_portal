from django.urls import path
from .views import pet_list, add_pet

urlpatterns = [
    path('', pet_list, name='pet_list'),
    path('add-pet/', add_pet, name='add_pet'),
]
