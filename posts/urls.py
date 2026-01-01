# posts/urls.py
from django.urls import path
from .api.views import PostListCreateAPIView, PostDetailUpdateDeleteAPIView

urlpatterns = [
    # مسیر /api/v1/posts/
    path('posts/', PostListCreateAPIView.as_view(), name='post_list_create'),
    # مسیر /api/v1/posts/1/
    path('posts/<int:pk>/', PostDetailUpdateDeleteAPIView.as_view(), name='post_detail_update_delete'),
]