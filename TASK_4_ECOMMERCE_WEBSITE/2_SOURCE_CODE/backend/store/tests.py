"""Automated tests for Task 4 — E-Commerce Website."""
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import CartItem, Category, Order, Product


class EcommerceStoreTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser("admin_t", "a@t.com", "StrongPass!123")
        self.customer = User.objects.create_user("cust_t", "c@t.com", "StrongPass!123")
        self.cat = Category.objects.create(name="Gadgets")
        self.product = Product.objects.create(
            category=self.cat,
            name="Smart Watch",
            description="Fitness tracker",
            price=Decimal("2500.00"),
            stock_quantity=5,
            is_available=True,
        )

    def test_public_storefront_and_search(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        resp = self.client.get(reverse("product_list"), {"q": "Smart Watch"})
        self.assertEqual(resp.context["result_count"], 1)
        self.assertEqual(self.client.get(reverse("product_detail", args=[self.product.slug])).status_code, 200)

    def test_cart_checkout_cod_and_stock_decrement(self):
        self.client.force_login(self.customer)
        self.client.post(reverse("cart_add", args=[self.product.pk]), {"quantity": 2})
        item = CartItem.objects.get(user=self.customer, product=self.product)
        self.assertEqual(item.quantity, 2)

        resp = self.client.post(
            reverse("checkout"),
            {
                "customer_name": "Test Buyer",
                "customer_email": "c@t.com",
                "customer_phone": "9876543210",
                "delivery_address": "10 Main St, Chennai",
            },
        )
        order = Order.objects.get(customer=self.customer)
        self.assertRedirects(resp, reverse("order_detail", args=[order.order_number]))
        self.assertEqual(order.payment_method, "Cash on Delivery")
        self.assertEqual(order.total_amount, Decimal("5000.00"))
        self.assertFalse(CartItem.objects.filter(user=self.customer).exists())
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 3)

    def test_customer_cannot_access_store_admin(self):
        self.client.force_login(self.customer)
        resp = self.client.get(reverse("admin_dashboard"))
        self.assertRedirects(resp, reverse("home"))

    def test_admin_can_update_order_status_and_manage_products(self):
        order = Order.objects.create(
            customer=self.customer,
            customer_name="Buyer",
            customer_email="c@t.com",
            customer_phone="9876543210",
            delivery_address="Addr",
            total_amount=Decimal("2500.00"),
        )
        self.client.force_login(self.admin)
        self.client.post(reverse("admin_order_detail", args=[order.pk]), {"status": Order.Status.SHIPPED})
        order.refresh_from_db()
        self.assertEqual(order.status, Order.Status.SHIPPED)
