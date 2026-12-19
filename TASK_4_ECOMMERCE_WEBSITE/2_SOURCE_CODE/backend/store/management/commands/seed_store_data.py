"""Idempotent store seeder for Task 4 — E-Commerce Website."""
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from backend.store.models import Category, CustomerProfile, Order, OrderItem, Product


class Command(BaseCommand):
    help = "Seeds store admin, demo customer, categories, products, and sample order."

    def handle(self, *args, **options):
        User = get_user_model()
        admin, _ = User.objects.get_or_create(
            username="admin",
            defaults={"email": "admin@shopnest.edu", "is_staff": True, "is_superuser": True, "first_name": "Store", "last_name": "Admin"},
        )
        admin.set_password("Admin@2026!SHOP")
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()

        customer, _ = User.objects.get_or_create(
            username="customer",
            defaults={"email": "customer@shopnest.edu", "first_name": "Divya", "last_name": "Rajan"},
        )
        customer.set_password("Shop@2026!CUST")
        customer.save()
        CustomerProfile.objects.get_or_create(
            user=customer,
            defaults={
                "phone": "+91 98400 55667",
                "address": "18 Lake View Road, Adyar",
                "city": "Chennai",
                "pincode": "600020",
            },
        )

        cat_defs = [
            ("Electronics", "Laptops, headphones, smart gadgets, and accessories."),
            ("Fashion", "Everyday apparel, footwear, and bags."),
            ("Home & Living", "Minimalist lighting, organizers, and kitchen essentials."),
            ("Books", "Technology, productivity, and design books."),
        ]
        cats = {}
        for name, desc in cat_defs:
            cat, _ = Category.objects.get_or_create(name=name, defaults={"description": desc})
            cats[name] = cat

        products_data = [
            ("Electronics", "Wireless Noise-Canceling Headphones", "4999.00", 18, "Over-ear Bluetooth 5.3 headphones with 40-hour battery life and rich bass."),
            ("Electronics", "Mechanical Gaming Keyboard", "3299.00", 12, "Compact TKL mechanical keyboard with tactile switches and white backlight."),
            ("Electronics", "USB-C Fast Charging Power Bank", "1899.00", 25, "20,000 mAh dual-port portable charger supporting 22.5W PD fast charging."),
            ("Fashion", "Classic Canvas Laptop Backpack", "1650.00", 14, "Water-resistant 15.6-inch commuter backpack with padded organizer pockets."),
            ("Fashion", "Lightweight Running Sneakers", "2799.00", 4, "Breathable knit upper sneakers engineered for daily runs and walking."),
            ("Home & Living", "Minimalist LED Desk Lamp", "1299.00", 20, "Touch-dimmable study lamp with three warm-to-cool color modes."),
            ("Home & Living", "Insulated Steel Travel Mug", "749.00", 30, "Double-wall vacuum insulated 500ml flask keeps drinks hot or cold for 12 hours."),
            ("Books", "Practical Full-Stack Django Guide", "899.00", 15, "Step-by-step handbook covering Django ORM, MySQL, templates, and deployment."),
        ]
        first_product = None
        for cat_name, name, price, stock, desc in products_data:
            p, _ = Product.objects.get_or_create(
                name=name,
                defaults={
                    "category": cats[cat_name],
                    "price": Decimal(price),
                    "stock_quantity": stock,
                    "is_available": True,
                    "description": desc,
                },
            )
            if first_product is None:
                first_product = p

        if not Order.objects.filter(customer=customer).exists() and first_product:
            order = Order.objects.create(
                order_number="ORD-DEMO-1001",
                customer=customer,
                customer_name="Divya Rajan",
                customer_email="customer@shopnest.edu",
                customer_phone="+91 98400 55667",
                delivery_address="18 Lake View Road, Adyar, Chennai - 600020",
                payment_method="Cash on Delivery",
                total_amount=first_product.price,
                status=Order.Status.DELIVERED,
            )
            OrderItem.objects.create(
                order=order,
                product=first_product,
                product_name=first_product.name,
                unit_price=first_product.price,
                quantity=1,
                line_total=first_product.price,
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Store ready: {Category.objects.count()} categories, {Product.objects.count()} products, "
                f"{Order.objects.count()} orders."
            )
        )
