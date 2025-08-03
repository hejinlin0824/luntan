# products/admin.py (正确的方式)

from django.contrib import admin
from .models import Product, Category
from mptt.admin import DraggableMPTTAdmin

# ↓↓↓ 使用 DraggableMPTTAdmin 替换 CategoryAdmin ↓↓↓
@admin.register(Category)
class CategoryAdmin(DraggableMPTTAdmin):
    list_display = ('tree_actions', 'indented_title', 'slug')
    list_display_links = ('indented_title',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('name', 'description')

# --- 确保文件末尾没有额外的 admin.site.register(...) 行 ---