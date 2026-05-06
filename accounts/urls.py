from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.user_dashboard, name='dashboard'),
    path('settings/', views.user_settings, name='settings'),
]