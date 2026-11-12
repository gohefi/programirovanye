from django.urls import path
from . import views

urlpatterns = [
    path('', views.pokemon_list, name='pokemon_list'),
    path('add/', views.add_pokemon, name='add_pokemon'),
    path('remove/<int:pokemon_id>/', views.remove_pokemon, name='remove_pokemon'),
    path('pokemon/<int:pokemon_id>/', views.pokemon_detail, name='pokemon_detail'),
    path('search/', views.search_pokemon, name='search_pokemon'),
    path('battle/', views.battle, name='battle'),
]