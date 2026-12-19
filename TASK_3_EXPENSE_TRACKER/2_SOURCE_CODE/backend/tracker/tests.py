"""Automated tests for Task 3 — Expense Tracker Web Application."""
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Category, Transaction, seed_default_categories


class ExpenseTrackerTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user1 = User.objects.create_user(
            username="alice", email="alice@example.com", password="StrongPassword!123"
        )
        self.user2 = User.objects.create_user(
            username="bob", email="bob@example.com", password="StrongPassword!123"
        )
        seed_default_categories(self.user1)
        seed_default_categories(self.user2)
        self.alice_salary = Category.objects.get(user=self.user1, name="Salary")
        self.alice_food = Category.objects.get(user=self.user1, name="Food & Dining")
        self.bob_food = Category.objects.get(user=self.user2, name="Food & Dining")

    def test_register_seeds_default_categories(self):
        resp = self.client.post(
            reverse("register"),
            {
                "username": "charlie",
                "first_name": "Charlie",
                "last_name": "Dev",
                "email": "charlie@example.com",
                "password1": "StrongPass!9876",
                "password2": "StrongPass!9876",
            },
        )
        self.assertRedirects(resp, reverse("dashboard"))
        charlie = get_user_model().objects.get(username="charlie")
        self.assertGreaterEqual(charlie.expense_categories.count(), 10)

    def test_strict_user_isolation(self):
        bob_tx = Transaction.objects.create(
            user=self.user2,
            transaction_type="Expense",
            category=self.bob_food,
            amount=Decimal("500.00"),
            description="Bob secret lunch",
            transaction_date=timezone.localdate(),
            payment_method="Cash",
        )
        self.client.force_login(self.user1)
        resp = self.client.get(reverse("transaction_list"))
        self.assertNotContains(resp, "Bob secret lunch")
        # Alice cannot edit or delete Bob's transaction
        self.assertEqual(self.client.get(reverse("transaction_edit", args=[bob_tx.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse("transaction_delete", args=[bob_tx.pk])).status_code, 404)
        self.assertTrue(Transaction.objects.filter(pk=bob_tx.pk).exists())

    def test_transaction_crud_and_dashboard_totals(self):
        self.client.force_login(self.user1)
        today = timezone.localdate().isoformat()
        self.client.post(
            reverse("transaction_create"),
            {
                "transaction_type": "Income",
                "amount": "50000.00",
                "category": self.alice_salary.pk,
                "description": "Salary credit",
                "transaction_date": today,
                "payment_method": "Bank Transfer",
            },
        )
        self.client.post(
            reverse("transaction_create"),
            {
                "transaction_type": "Expense",
                "amount": "2500.00",
                "category": self.alice_food.pk,
                "description": "Groceries",
                "transaction_date": today,
                "payment_method": "UPI",
            },
        )
        dash = self.client.get(reverse("dashboard"))
        self.assertEqual(dash.context["total_income"], Decimal("50000.00"))
        self.assertEqual(dash.context["total_expenses"], Decimal("2500.00"))
        self.assertEqual(dash.context["current_balance"], Decimal("47500.00"))

        tx = Transaction.objects.get(user=self.user1, description="Groceries")
        self.client.post(
            reverse("transaction_edit", args=[tx.pk]),
            {
                "transaction_type": "Expense",
                "amount": "3000.00",
                "category": self.alice_food.pk,
                "description": "Groceries updated",
                "transaction_date": today,
                "payment_method": "Card",
            },
        )
        tx.refresh_from_db()
        self.assertEqual(tx.amount, Decimal("3000.00"))

        # Protected delete on category with transactions
        self.client.post(reverse("category_delete", args=[self.alice_food.pk]))
        self.assertTrue(Category.objects.filter(pk=self.alice_food.pk).exists())

        # Delete transaction
        self.client.post(reverse("transaction_delete", args=[tx.pk]))
        self.assertFalse(Transaction.objects.filter(pk=tx.pk).exists())

    def test_search_filter_and_monthly_report(self):
        today = timezone.localdate()
        Transaction.objects.create(
            user=self.user1,
            transaction_type="Expense",
            category=self.alice_food,
            amount=Decimal("750.00"),
            description="Coffee shop meeting",
            transaction_date=today,
            payment_method="UPI",
        )
        self.client.force_login(self.user1)
        resp = self.client.get(reverse("transaction_list"), {"q": "Coffee", "method": "UPI"})
        self.assertEqual(resp.context["result_count"], 1)
        report = self.client.get(reverse("monthly_report"), {"year": today.year, "month": today.month})
        self.assertEqual(report.status_code, 200)
        self.assertEqual(report.context["expense"], Decimal("750.00"))

    def test_mismatched_category_type_rejected(self):
        self.client.force_login(self.user1)
        self.client.post(
            reverse("transaction_create"),
            {
                "transaction_type": "Income",
                "amount": "1000.00",
                "category": self.alice_food.pk,  # Expense category!
                "description": "Invalid mismatch",
                "transaction_date": timezone.localdate().isoformat(),
                "payment_method": "Cash",
            },
        )
        self.assertFalse(Transaction.objects.filter(description="Invalid mismatch").exists())
