# cart/context_processors.py
from .models import Cart

def cart_processor(request):
    cart_total_items = 0
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        cart_total_items = cart.get_total_items()
    else:
        session_key = request.session.session_key
        if session_key:
            try:
                cart = Cart.objects.get(session_key=session_key)
                cart_total_items = cart.get_total_items()
            except Cart.DoesNotExist:
                pass

    return {'cart_total_items': cart_total_items}