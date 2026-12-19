"""Database models for Task 3 — Expense Tracker Web Application."""
from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


DEFAULT_CATEGORIES = [
    ("Salary", "Income", "#10b981"),
    ("Freelance", "Income", "#0ea5e9"),
    ("Investments", "Income", "#14b8a6"),
    ("Other Income", "Income", "#6366f1"),
    ("Food & Dining", "Expense", "#ef4444"),
    ("Rent & Utilities", "Expense", "#f97316"),
    ("Transportation", "Expense", "#eab308"),
    ("Shopping", "Expense", "#ec4899"),
    ("Healthcare", "Expense", "#8b5cf6"),
    ("Entertainment", "Expense", "#06b6d4"),
    ("Education", "Expense", "#3b82f6"),
    ("Other Expense", "Expense", "#64748b"),
]


class Category(models.Model):
    class CategoryType(models.TextChoices):
        INCOME = "Income", "Income"
        EXPENSE = "Expense", "Expense"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="expense_categories",
    )
    name = models.CharField(max_length=80)
    category_type = models.CharField(
        max_length=10,
        choices=CategoryType.choices,
        default=CategoryType.EXPENSE,
    )
    color = models.CharField(max_length=7, default="#10b981")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["category_type", "name"]
        verbose_name_plural = "Categories"
        constraints = [
            models.UniqueConstraint(
                fields=["user", "name", "category_type"],
                name="unique_user_category_type",
            )
        ]

    def __str__(self) -> str:
        return f"{self.name} ({self.category_type})"


class Transaction(models.Model):
    class TransactionType(models.TextChoices):
        INCOME = "Income", "Income"
        EXPENSE = "Expense", "Expense"

    class PaymentMethod(models.TextChoices):
        CASH = "Cash", "Cash"
        CARD = "Card", "Card"
        UPI = "UPI", "UPI"
        BANK_TRANSFER = "Bank Transfer", "Bank Transfer"
        OTHER = "Other", "Other"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="transactions",
    )
    transaction_type = models.CharField(
        max_length=10,
        choices=TransactionType.choices,
    )
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="transactions",
    )
    description = models.CharField(max_length=255)
    transaction_date = models.DateField(default=timezone.localdate)
    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.UPI,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-transaction_date", "-id"]
        indexes = [
            models.Index(fields=["user", "transaction_date"]),
            models.Index(fields=["user", "transaction_type"]),
        ]

    def clean(self) -> None:
        super().clean()
        if self.category_id and self.user_id and self.category.user_id != self.user_id:
            raise ValidationError({"category": "Selected category does not belong to you."})
        if self.category_id and self.transaction_type and self.category.category_type != self.transaction_type:
            raise ValidationError(
                {"category": f"Please select a valid {self.transaction_type} category."}
            )

    def __str__(self) -> str:
        return f"{self.transaction_type} | {self.amount} | {self.description}"


def seed_default_categories(user) -> None:
    for name, ctype, color in DEFAULT_CATEGORIES:
        Category.objects.get_or_create(
            user=user,
            name=name,
            category_type=ctype,
            defaults={"color": color},
        )
