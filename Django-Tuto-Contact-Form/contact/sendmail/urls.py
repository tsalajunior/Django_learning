from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path('', views.contact_view, name='contact'),
    path('confirmation/', views.confirmation_view, name='confirmation'),
]
