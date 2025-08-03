# recharge/urls.py

from django.urls import path
from . import views

app_name = 'recharge'

urlpatterns = [
    # 当用户访问 /recharge/create/ 时，会调用 create_recharge_order 视图
    path('create/', views.create_recharge_order, name='create_recharge_order'),
    path('my-orders/', views.my_orders, name='my_orders'), # <-- 添加这一行
    # 商品订单创建（下单确认）页面
    path('notification/<int:order_id>/', views.payment_notification, name='payment_notification'),
    path('order/create/', views.order_create, name='order_create'), # <-- 关键是加上这一行
]