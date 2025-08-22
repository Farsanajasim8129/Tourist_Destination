from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  
    path('destinations/', views.destination_list, name='destination_list'),
    path('create/', views.destination_create, name='destination_create'),
    path('update/<int:pk>/', views.destination_update, name='destination_update'),
    path('delete/<int:pk>/', views.destination_delete, name='destination_delete'),
      path('search/', views.destination_search, name='destination_search'),
]