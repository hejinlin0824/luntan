# recharge/views.py

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404

# 导入我们在这个 app 中定义的所有模型
from .models import RechargeOrder, Order, OrderItem

# 也需要导入用户的 Profile 模型和购物车模型
from users.models import Profile
from cart.models import Cart
from .forms import RechargeForm # 导入我们新的表单

@login_required
def create_recharge_order(request):
    if request.method == 'POST':
        form = RechargeForm(request.POST)
        # 使用 form.is_valid() 进行严格的数据验证
        if form.is_valid():
            # 从 form.cleaned_data 中获取干净、安全的数据
            amount = form.cleaned_data['amount']
            order = RechargeOrder.objects.create(user=request.user, amount=amount)
            return render(request, 'recharge/pending.html', {'order': order})
    else:
        form = RechargeForm()

    # 无论是 GET 请求还是表单验证失败，都渲染带有表单的页面
    return render(request, 'recharge/create.html', {'form': form})


@login_required
def order_create(request):
    """处理用户用点数下单的视图"""
    try:
        cart = Cart.objects.get(user=request.user)
        if not cart.items.exists():
            return redirect('cart:cart_detail') # 空购物车不能下单
    except Cart.DoesNotExist:
        return redirect('cart:cart_detail') # 没有购物车也不能下单

    total_cost = cart.get_total_price()
    user_profile = request.user.profile

    # 检查点数是否充足
    if user_profile.points < total_cost:
        # 点数不足，重定向到充值页面
        return redirect('recharge:create_recharge_order') 

    # 如果是 POST 请求 (例如用户在确认页面点击了“确认购买”)
    if request.method == 'POST':
        # 1. 扣除点数
        user_profile.points -= total_cost
        user_profile.save()

        # 2. 创建订单和订单项
        order = Order.objects.create(user=request.user, paid=True, status='processing')
        for item in cart.items.all():
            OrderItem.objects.create(order=order,
                                     product=item.product,
                                     price=item.product.price,
                                     quantity=item.quantity)
        
        # 3. 清空购物车 (删除购物车对象及其所有关联的条目)
        cart.delete()

        # 4. 跳转到“我的订单”页面
        return redirect('recharge:my_orders')
    
    # 如果是 GET 请求，显示一个让用户最终确认的页面
    return render(request, 'recharge/confirm_purchase.html', {'cart': cart, 'total_cost': total_cost})


@login_required
def my_orders(request):
    """显示当前用户所有商品订单的视图"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'recharge/my_orders.html', {'orders': orders})

@login_required
def payment_notification(request, order_id):
    order = get_object_or_404(RechargeOrder, id=order_id, user=request.user)

    # 只有待付款的订单才能点击
    if order.status == 'pending':
        # 更新订单状态为“待确认”
        order.status = 'awaiting_confirmation'
        order.save()

        # 准备并发送邮件
        subject = f'用户充值支付确认 - 订单号 {order.order_number}'
        message = f"""
        用户 {request.user.username} (ID: {request.user.id}) 声称已支付了以下充值订单，请尽快登录后台核实并处理。

        订单号: {order.order_number}
        充值金额: {order.amount} 元
        订单时间: {order.created_at.strftime('%Y-%m-%d %H:%M:%S')}

        请登录后台，在 Recharge Orders 中找到此订单，确认收款后将状态修改为“已完成”以给用户加点。
        """
        from_email = '1285021260@qq.com'
        recipient_list = ['1285021260@qq.com']

        send_mail(subject, message, from_email, recipient_list, fail_silently=False)

    # 重定向到购物车页面
    return redirect('cart:cart_detail')