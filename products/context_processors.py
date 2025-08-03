# products/context_processors.py
from .models import Category

def menu_categories(request):
    # 获取所有分类，MPTT 会高效地处理它们
    categories = Category.objects.all()
    return {'menu_categories': categories}