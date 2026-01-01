# accounts/serializers.py
from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    # فیلد password فقط برای ورودی و نه خروجی (Write-only)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'region', 'bio', 'password')
        read_only_fields = ('id',)

    def create(self, validated_data):
        # ساخت یوزر جدید با پسورد هش شده
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password'],
            email=validated_data.get('email', ''),
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            region=validated_data.get('region', ''),
            bio=validated_data.get('bio', ''),
        )
        return user