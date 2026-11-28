from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = 'Add 20 sample products'

    def handle(self, *args, **kwargs):

        products = [
            ('Laptop', 'High performance laptop', 45000, 'Electronics', 10),
            ('Smartphone', 'Latest Android smartphone', 15000, 'Electronics', 20),
            ('Headphones', 'Wireless headphones', 1200, 'Accessories', 30),
            ('Keyboard', 'Mechanical gaming keyboard', 2500, 'Accessories', 15),
            ('Mouse', 'Wireless computer mouse', 800, 'Accessories', 25),
            ('Monitor', '24-inch LED monitor', 8500, 'Electronics', 12),
            ('Tablet', '10-inch touchscreen tablet', 12000, 'Electronics', 8),
            ('Smart Watch', 'Fitness smart watch', 3500, 'Accessories', 18),
            ('Backpack', 'Waterproof school backpack', 950, 'Bags', 40),
            ('Shoes', 'Comfortable running shoes', 2200, 'Fashion', 20),
            ('T-Shirt', 'Cotton casual T-shirt', 450, 'Fashion', 50),
            ('Jeans', 'Classic denim jeans', 1100, 'Fashion', 30),
            ('Jacket', 'Winter casual jacket', 2800, 'Fashion', 15),
            ('Water Bottle', 'Stainless steel water bottle', 350, 'Home', 60),
            ('Coffee Maker', 'Automatic coffee maker', 3200, 'Home', 10),
            ('Blender', 'Electric kitchen blender', 1800, 'Home', 14),
            ('Desk Lamp', 'LED adjustable desk lamp', 650, 'Home', 22),
            ('Gaming Chair', 'Ergonomic gaming chair', 7500, 'Furniture', 7),
            ('Bookshelf', 'Wooden storage bookshelf', 4200, 'Furniture', 5),
            ('Sunglasses', 'UV protection sunglasses', 750, 'Fashion', 35),
        ]

        for item in products:
            Product.objects.update_or_create(
                name=item[0],
                defaults={
                    'description': item[1],
                    'price': item[2],
                    'category': item[3],
                    'stock': item[4],
                }
            )

        self.stdout.write(
            self.style.SUCCESS('Successfully added 20 products!')
        )