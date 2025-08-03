# products/views.py (最终版本)

from django.shortcuts import render, get_object_or_404
from .models import Product, Category
from django.core.paginator import Paginator # 导入分页器

def product_list(request, category_slug=None):
    category = None
    products_list = Product.objects.all() # 先获取所有商品，注意变量名是 products_list

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        descendants = category.get_descendants(include_self=True)
        products_list = Product.objects.filter(category__in=descendants)

    # ---- 分页逻辑 ----
    # 1. 创建 Paginator 对象，每页显示 20 个商品
    paginator = Paginator(products_list.order_by('created_at'), 20) 

    # 2. 从 URL 中获取用户想看的页码
    page_number = request.GET.get('page')

    # 3. 获取指定页码的 Page 对象
    page_obj = paginator.get_page(page_number)
    # ------------------

    # 我们不再需要在这里查询 categories，因为它已经由上下文处理器全局提供了
    context = {
        'category': category,
        'page_obj': page_obj, # 传递给模板的是分页后的 page_obj 对象
    }
    return render(request, 'products/product_list.html', context)

# ↓↓↓ 添加这个新的视图函数 ↓↓↓
def product_detail(request, id, slug):
    """商品详情页视图"""
    # 使用 get_object_or_404 可以优雅地处理商品不存在的情况
    product = get_object_or_404(Product, id=id, slug=slug)
    
    context = {
        'product': product
    }
    return render(request, 'products/product_detail.html', context)