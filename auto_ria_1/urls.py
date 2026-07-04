from django.urls import path, include
from .views import home_view, profile_create_view
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('create/', views.profile_create_view, name='profile_create'),
    path('my-profile/', views.profile_view, name='profile_view'),
]