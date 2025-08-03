# mall_project/views.py
from django.shortcuts import render
from products.models import Category, Product # 导入 Product

def homepage(request):
    # 使用 mptt 的 level=0 筛选器，只获取顶级分类
    top_level_categories = Category.objects.filter(level=0)

    # 使用 order_by('?') 来随机排序，然后取前8个作为推荐商品
    recommended_products = Product.objects.order_by('?')[:8]

    context = {
        'categories': top_level_categories,
        'recommended_products': recommended_products,
    }
    return render(request, 'homepage.html', context)