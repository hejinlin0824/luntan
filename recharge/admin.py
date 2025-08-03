# recharge/admin.py

from django.contrib import admin
from .models import Order, OrderItem, RechargeOrder # 确保导入了所有需要的模型

# 第一步：先定义 OrderItemInline
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    raw_id_fields = ['product']
    readonly_fields = ('price', 'quantity') # 在订单详情页中设为只读，防止误改
    extra = 0 # 不显示额外的空行

# 第二步：再定义 OrderAdmin，并在其中使用 OrderItemInline
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'order_number', 'user', 'paid', 'status', 'created_at']
    list_filter = ['paid', 'status', 'created_at']
    search_fields = ['order_number', 'user__username']
    inlines = [OrderItemInline] # 把上面定义的 OrderItemInline 加载进来

# 最后，注册你的充值订单模型
@admin.register(RechargeOrder)
class RechargeOrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'order_number', 'amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')

    def save_model(self, request, obj, form, change):
        # change=True 表示这是一个编辑操作，而不是新建
        if change:
            # form.initial['status'] 获取的是修改前的状态值
            # form.cleaned_data['status'] 获取的是你刚刚在后台选择的新状态值
            was_completed = form.initial.get('status') == 'completed'
            is_now_completed = form.cleaned_data.get('status') == 'completed'

            # 只有当状态从“未完成”变为“已完成”时，才执行加点操作
            if not was_completed and is_now_completed:
                try:
                    profile = obj.user.profile
                    profile.points += obj.amount
                    profile.save()
                    # 在后台顶部显示一个成功的绿色提示信息
                    self.message_user(request, f"成功为用户 {obj.user.username} 增加了 {obj.amount} 点数。")
                except Exception as e:
                    # 如果发生意外（比如用户没有profile），也给出提示
                    self.message_user(request, f"为用户加点时出错: {e}", level='ERROR')

        # 调用父类的方法，完成最终的保存操作
        super().save_model(request, obj, form, change)