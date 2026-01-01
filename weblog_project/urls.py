"""
URL configuration for weblog_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
# weblog_project/urls.py

from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
# 👇 ۱. وارد کردن View مربوط به صفحه اصلی
from core.views import home_page 


urlpatterns = [
    # 👇 ۲. اضافه کردن مسیر ریشه (/) به صفحه HTML
    path('', home_page, name='home'), 
    
    path('admin/', admin.site.urls),
    
    # API URLs
    path('api/v1/', include('accounts.urls')),
    path('api/v1/', include('posts.api.urls')),
    
    # JWT Authentication Endpoints
    path('api/v1/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v1/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # 👇 ۳. اضافه کردن مسیرهای عمومی core (شامل health check)
    path('core/', include('core.urls')), 
]
