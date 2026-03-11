# core/urls.py
from django.urls import path
from .views import testing_view

urlpatterns = [
    path('testing/', testing_view, name='testing'),
]