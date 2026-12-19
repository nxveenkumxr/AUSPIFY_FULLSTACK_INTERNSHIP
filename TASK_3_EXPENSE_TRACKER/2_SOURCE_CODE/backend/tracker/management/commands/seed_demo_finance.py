"""Idempotent demo user & finance records seeder for Task 3 — Expense Tracker."""
from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from backend.tracker.models import Category, Transaction, seed_default_categories


def _shift_month(year: int, month: int, delta: int) -> tuple[int, int]:
    total = year * 12 + (month - 1) + delta
    return total // 12, (total % 12) + 1


class Command(BaseCommand):
    help = "Seeds demo user account, categories, and multi-month transactions."

    def handle(self, *args, **options):
        User = get_user_model()
        user, created = User.objects.get_or_create(
            username="demo_user",
            defaults={
                "email": "demo@auspify.edu",
                "first_name": "Arjun",
                "last_name": "Kumar",
            },
        )
        user.set_password("Demo@2026!EXP")
        user.save()
        seed_default_categories(user)

        if user.transactions.exists():
            self.stdout.write(
                self.style.SUCCESS(
                    f"Demo user '{user.username}' already has {user.transactions.count()} transactions."
                )
            )
            return

        cats = {(c.name, c.category_type): c for c in Category.objects.filter(user=user)}
        today = timezone.localdate()

        entries = [
            # Current month
            (0, 1, "Income", "Salary", "65000.00", "Monthly Software Salary", "Bank Transfer"),
            (0, 5, "Income", "Freelance", "12000.00", "Web Design Freelance Project", "UPI"),
            (0, 2, "Expense", "Rent & Utilities", "16500.00", "Apartment Rent & Electricity", "Bank Transfer"),
            (0, 4, "Expense", "Food & Dining", "4250.00", "Groceries & Weekend Dinner", "UPI"),
            (0, 6, "Expense", "Transportation", "2800.00", "Fuel & Metro Pass", "Card"),
            (0, 8, "Expense", "Shopping", "5400.00", "Running Shoes & Apparel", "Card"),
            (0, 10, "Expense", "Entertainment", "1200.00", "Streaming & Movie Tickets", "UPI"),
            # Last month
            (-1, 1, "Income", "Salary", "65000.00", "Monthly Software Salary", "Bank Transfer"),
            (-1, 3, "Expense", "Rent & Utilities", "16200.00", "Apartment Rent & Broadband", "Bank Transfer"),
            (-1, 7, "Expense", "Food & Dining", "6100.00", "Supermarket & Dining Out", "UPI"),
            (-1, 12, "Expense", "Education", "3500.00", "Online Python Certification", "Card"),
            (-1, 15, "Expense", "Healthcare", "1850.00", "Dental Checkup & Pharmacy", "Cash"),
            # 2 months ago
            (-2, 1, "Income", "Salary", "62000.00", "Monthly Software Salary", "Bank Transfer"),
            (-2, 10, "Income", "Investments", "4500.00", "Dividend Payout", "Bank Transfer"),
            (-2, 4, "Expense", "Rent & Utilities", "15800.00", "Apartment Rent & Water Bill", "Bank Transfer"),
            (-2, 9, "Expense", "Food & Dining", "5200.00", "Monthly Groceries", "UPI"),
            (-2, 14, "Expense", "Transportation", "3100.00", "Cab & Intercity Bus", "UPI"),
            # 3 months ago
            (-3, 1, "Income", "Salary", "62000.00", "Monthly Software Salary", "Bank Transfer"),
            (-3, 5, "Expense", "Rent & Utilities", "15800.00", "Apartment Rent", "Bank Transfer"),
            (-3, 11, "Expense", "Shopping", "7200.00", "Headphones & Accessories", "Card"),
        ]

        created_tx = 0
        for m_offset, day, t_type, cat_name, amount, desc, method in entries:
            y, m = _shift_month(today.year, today.month, m_offset)
            tx_date = date(y, m, min(day, today.day if m_offset == 0 else 28))
            Transaction.objects.create(
                user=user,
                transaction_type=t_type,
                category=cats[(cat_name, t_type)],
                amount=Decimal(amount),
                description=desc,
                transaction_date=tx_date,
                payment_method=method,
            )
            created_tx += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Demo ready: user='{user.username}', categories={user.expense_categories.count()}, "
                f"transactions={created_tx}."
            )
        )
