# products/urls.py

from django.urls import path
from . import views

app_name = 'products'  # 定义应用的命名空间

urlpatterns = [
    path('', views.product_list, name='product_list'),
    # 按分类显示商品的URL
    path('category/<slug:category_slug>/', views.product_list, name='product_list_by_category'),
    # ↓↓↓ 添加这条新的 URL 规则 ↓↓↓
    path('product/<int:id>/<slug:slug>/', views.product_detail, name='product_detail'),

]