from django.contrib import admin

from .models import CartItem, Category, CustomerProfile, Order, OrderItem, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "stock_quantity", "is_available")
    list_filter = ("category", "is_available")
    search_fields = ("name", "description")


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("order_number", "customer", "total_amount", "payment_method", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("order_number", "customer__username", "customer_email")
    inlines = (OrderItemInline,)


admin.site.register(CustomerProfile)
admin.site.register(CartItem)
