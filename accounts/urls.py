# accounts/urls.py
from django.urls import path
from .views import RegisterUserView

urlpatterns = [
    # مسیر /api/v1/register/
    path('register/', RegisterUserView.as_view(), name='user_register'),
]