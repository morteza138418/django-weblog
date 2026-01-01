# posts/api/urls.py

from django.urls import path
from rest_framework import routers
from .views import PostListCreateAPIView, PostDetailUpdateDeleteAPIView

# ما از ViewSets استفاده نکردیم، بنابراین از ساختار path ساده استفاده می‌کنیم.

urlpatterns = [
    # مسیر برای لیست کردن همه پست‌ها و ساخت پست جدید
    path('posts/', PostListCreateAPIView.as_view(), name='posts-list-create'),
    
    # مسیر برای جزئیات، ویرایش و حذف یک پست
    path('posts/<int:pk>/', PostDetailUpdateDeleteAPIView.as_view(), name='posts-detail-update-delete'),
]