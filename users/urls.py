# users/urls.py

from django.urls import path, include
from . import views
from django.contrib.auth.views import LoginView, LogoutView

app_name = 'users'

urlpatterns = [
    # 注册页面
    path('register/', views.register, name='register'),
    
    # 登录页面 (使用 Django 内置的 LoginView)
    path('login/', LoginView.as_view(template_name='users/login.html'), name='login'),
    
    # 登出功能 (使用 Django 内置的 LogoutView)
    path('logout/', LogoutView.as_view(), name='logout'),
]