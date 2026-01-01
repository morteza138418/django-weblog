# posts/admin.py

from django.contrib import admin
from .models import Post
from django.utils.translation import gettext_lazy as _ # برای نام اکشن

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # فیلدهای نمایش، فیلترینگ و جستجو که قبلاً تعریف کردیم:
    list_display = (
        'title', 
        'author', 
        'is_published', 
        'created_at'
    )
    list_filter = (
        'is_published', 
        'author'
    )
    search_fields = (
        'title', 
        'body', 
        'author__username'
    )
    readonly_fields = ('created_at',)
    ordering = ('-created_at',)

    # 👇 اضافه کردن لیست اکشن‌ها
    actions = ['make_published'] 
    
    # 👇 تعریف اکشن سفارشی "انتشار گروهی"
    @admin.action(description=_('انتشار پست‌های انتخاب شده'))
    def make_published(self, request, queryset):
        # این متد فیلد is_published را برای تمام رکوردهای انتخاب شده به True تغییر می‌دهد.
        updated = queryset.update(is_published=True)
        
        # نمایش پیغام موفقیت به کاربر
        self.message_user(
            request,
            _('%d پست با موفقیت منتشر شد.') % updated,
            level='success' # پیام موفقیت‌آمیز
        )