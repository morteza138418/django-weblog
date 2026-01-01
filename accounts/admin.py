# accounts/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# ثبت مدل یوزر سفارشی در پنل ادمین
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # فیلدهای اضافی برای نمایش در صفحه لیست کاربران (List Display)
    list_display = (
        'username', 
        'email', 
        'first_name', 
        'last_name', 
        'is_staff',
        'region' # فیلد سفارشی
    )
    
    # فیلدهای قابل جستجو در لیست کاربران
    search_fields = ('username', 'email', 'first_name', 'last_name', 'region')
    
    # فیلدهای قابل فیلتر
    list_filter = ('is_staff', 'is_active', 'is_superuser', 'region')

    # دسته‌بندی فیلدها در صفحه جزئیات کاربر
    # این بخش به شما اجازه می‌دهد فیلدهای سفارشی را به بخش‌های موجود اضافه کنید.
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('region', 'bio')}), # اضافه کردن فیلدهای جدید
    )
    # اضافه کردن فیلدهای سفارشی به بخش افزودن کاربر جدید
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('region', 'bio')}),
    )