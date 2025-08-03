from django.db import models
from mptt.models import MPTTModel, TreeForeignKey



class Category(MPTTModel): # 继承 MPTTModel 而不是 models.Model
    name = models.CharField(max_length=100, unique=True, verbose_name="分类名称")
    slug = models.SlugField(max_length=100, unique=True, help_text="用于生成URL的唯一标识")
    
    # ↓↓↓ 添加 parent 字段，建立父子关系 ↓↓↓
    parent = TreeForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children', db_index=True, verbose_name='父分类')

    class MPTTMeta:
        order_insertion_by = ['name'] # 同一级分类按名称排序

    class Meta:
        verbose_name = "商品分类"
        verbose_name_plural = verbose_name
        # unique_together = ('parent', 'slug',) # 如果需要，可以确保同一父分类下slug唯一

    def __str__(self):
        return self.name




class Product(models.Model):
    # ↓↓↓ 为 Product 添加 category 字段 ↓↓↓
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE, verbose_name="所属分类")
     # ↓↓↓ 添加 image 字段 ↓↓↓
    image = models.ImageField(upload_to='products/%Y/%m/%d/', blank=True, null=True, verbose_name="商品图片")
    # ↓↓↓ 添加 slug 字段 ↓↓↓
    slug = models.SlugField(max_length=200, db_index=True)
    
    name = models.CharField(max_length=200, verbose_name="商品名称")
    description = models.TextField(verbose_name="商品描述")

    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="价格")
    stock = models.IntegerField(default=0, verbose_name="库存")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "商品"
        verbose_name_plural = verbose_name