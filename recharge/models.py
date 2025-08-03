# recharge/models.py

import uuid
from django.db import models
from django.conf import settings
from products.models import Product

# 充值订单模型
class RechargeOrder(models.Model):
    STATUS_CHOICES = (
        ('pending', '待处理'), 
        ('awaiting_confirmation', '待确认'), # <-- 新增状态
        ('completed', '已完成')
    )
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    order_number = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Recharge {self.order_number} by {self.user.username}"


# 商品订单模型
class Order(models.Model):
    STATUS_CHOICES = (
        ('processing', '正在出货'),
        ('shipped', '已发出'),
        ('completed', '已完结'),
    )
    order_number = models.UUIDField(default=uuid.uuid4, editable=False, unique=True, verbose_name="订单号")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="用户")
    
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新时间")
    paid = models.BooleanField(default=True, verbose_name="是否已支付") # 用点数支付，所以一旦创建就是已支付
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='processing', verbose_name="订单状态")

    class Meta:
        ordering = ('-created_at',)
        verbose_name = "商品订单"
        verbose_name_plural = "商品订单"

    def __str__(self):
        return f"Order {self.id}"

    def get_total_cost(self):
        return sum(item.get_cost() for item in self.items.all())


# 订单项模型
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE, verbose_name="订单")
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.CASCADE, verbose_name="商品")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="价格")
    quantity = models.PositiveIntegerField(default=1, verbose_name="数量")

    def __str__(self):
        return str(self.id)

    def get_cost(self):
        return self.price * self.quantity