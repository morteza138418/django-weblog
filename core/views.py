# core/views.py

from django.http import JsonResponse, HttpResponse # 👇 HttpResponse را اضافه کنید

# ویو جدید برای نمایش صفحه اصلی وبلاگ (HTML)
def home_page(request):
    """ یک ویو ساده برای نمایش صفحه اصلی در مسیر ریشه / """
    return HttpResponse("<h1>🟢 به وبلاگ REST API خوش آمدید.</h1><p>اینجا مسیر اصلی پروژه است.</p><p>برای مشاهده APIها به آدرس <strong>/api/v1/posts/</strong> بروید.</p>")


# ویوی Health Check (همانطور که قبلاً تعریف کردید)
def health_check(request):
    return JsonResponse({'status': 'ok', 'message': 'API is running successfully'}, status=200)