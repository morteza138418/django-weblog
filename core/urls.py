# core/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # مسیر برای بررسی سلامت API
    path('health/', views.health_check, name='health_check'),
    # توجه: مسیر ریشه (/) در فایل weblog_project/urls.py تعریف خواهد شد.
]