from django.urls import path
from . import views

urlpatterns = [
    path('', views.breeds_list, name='breeds_list'),
    path('images/', views.dog_images, name='dog_images'),
]