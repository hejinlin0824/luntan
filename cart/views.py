# cart/views.py
from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product
from .models import Cart, CartItem

def _get_or_create_cart(request):
    """一个辅助函数，用于获取或创建购物车"""
    if request.user.is_authenticated:
        # 对登录用户，获取或创建与用户关联的购物车
        cart, created = Cart.objects.get_or_create(user=request.user)
    else:
        # 对匿名用户，使用 session key
        session_key = request.session.session_key
        if not session_key:
            request.session.create()
            session_key = request.session.session_key
        cart, created = Cart.objects.get_or_create(session_key=session_key)
    return cart

# cart/views.py

def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = _get_or_create_cart(request)
    
    # 从 POST 请求中获取数量，如果获取不到默认为1
    quantity = int(request.POST.get('quantity', 1))

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart, 
        product=product,
        # 如果是新创建的条目，直接使用指定的数量
        defaults={'quantity': quantity}
    )

    if not created:
        # 如果条目已存在, 则在原有数量上增加
        cart_item.quantity += quantity
    
    cart_item.save()
    return redirect('cart:cart_detail')

def cart_remove(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = _get_or_create_cart(request)
    try:
        cart_item = CartItem.objects.get(cart=cart, product=product)
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
    except CartItem.DoesNotExist:
        pass # 如果条目不存在，则什么也不做
    return redirect('cart:cart_detail')

def cart_item_delete(request, product_id):
    """完全删除一个购物车条目"""
    product = get_object_or_404(Product, id=product_id)
    cart = _get_or_create_cart(request)
    CartItem.objects.filter(cart=cart, product=product).delete()
    return redirect('cart:cart_detail')

def cart_detail(request):
    cart = _get_or_create_cart(request)
    cart_items = cart.items.all().order_by('id')
    context = {
        'cart': cart,
        'cart_items': cart_items
    }
    return render(request, 'cart/detail.html', context)