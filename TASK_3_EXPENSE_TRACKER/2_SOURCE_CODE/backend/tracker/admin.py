from django.contrib import admin

from .models import Category, Transaction


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "category_type", "user", "color", "created_at")
    list_filter = ("category_type",)
    search_fields = ("name", "user__username")


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = (
        "transaction_date",
        "user",
        "transaction_type",
        "category",
        "amount",
        "payment_method",
        "description",
    )
    list_filter = ("transaction_type", "payment_method", "transaction_date")
    search_fields = ("description", "category__name", "user__username")
