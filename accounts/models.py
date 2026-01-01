# accounts/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # این فیلد را به جای country_region/region تعریف می‌کنیم
    region = models.CharField(max_length=80, blank=True)
    bio = models.TextField(blank=True, null=True, verbose_name="Biography")

    # 👇 فیکس‌های related_name برای رفع خطای E304
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='account_user_groups', 
        blank=True,
        help_text=('The groups this user belongs to.'),
        related_query_name='user',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='account_user_permissions', 
        blank=True,
        help_text=('Specific permissions for this user.'),
        related_query_name='user',
    )

    def __str__(self):
        return self.username