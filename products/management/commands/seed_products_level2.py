# products/management/commands/seed_products_level2.py

import random
from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Product, Category

class Command(BaseCommand):
    help = 'Seeds the database with products for each second-level category.'

    def add_arguments(self, parser):
        parser.add_argument(
            'num_per_category', 
            type=int, 
            help='Indicates the number of products to create per second-level category'
        )

    def handle(self, *args, **options):
        self.stdout.write('Seeding products for second-level categories...')
        
        num_to_create = options['num_per_category']
        faker = Faker('zh_CN') # 使用中文数据生成器

        # 使用 MPTT 的 level=1 筛选器，只获取所有二级分类
        # (顶级是 level=0)
        second_level_categories = Category.objects.filter(level=1)

        if not second_level_categories.exists():
            self.stdout.write(self.style.WARNING('No second-level categories found. Please create them in the admin first.'))
            return

        product_count = 0
        for category in second_level_categories:
            self.stdout.write(f'  - Seeding for category: {category.name}')
            for _ in range(num_to_create):
                Product.objects.create(
                    category=category,
                    name=f"{category.name} - {faker.word()}{random.choice(['套装', '工具', '设备', '系列', '优选'])}",
                    description=faker.paragraph(nb_sentences=5),
                    price=round(random.uniform(50.0, 2000.0), 2),
                    stock=random.randint(10, 200)
                )
                product_count += 1
        
        self.stdout.write(self.style.SUCCESS(f'Successfully created {product_count} new products across {second_level_categories.count()} second-level categories.'))