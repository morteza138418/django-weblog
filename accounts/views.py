# accounts/views.py
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .serializers import UserSerializer

# API برای ثبت نام کاربر (POST request)
class RegisterUserView(generics.CreateAPIView):
    queryset = UserSerializer.Meta.model.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]