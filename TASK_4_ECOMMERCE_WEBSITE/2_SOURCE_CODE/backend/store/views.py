"""Views for Task 4 — E-Commerce Website (Customer Storefront + Admin Panel)."""
from decimal import Decimal
from functools import wraps

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db import transaction
from django.db.models import Count, ProtectedError, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import (
    CategoryForm,
    CheckoutForm,
    CustomerProfileForm,
    CustomerRegisterForm,
    LoginForm,
    OrderStatusForm,
    ProductForm,
)
from .models import CartItem, Category, CustomerProfile, Order, OrderItem, Product


def staff_required(view_func):
    @login_required(login_url="login")
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, "Store administrator access required.")
            return redirect("home")
        return view_func(request, *args, **kwargs)

    return _wrapped


# ---------- Public Storefront ----------
def home(request):
    featured_products = Product.objects.filter(is_available=True).select_related("category")[:8]
    categories = Category.objects.annotate(product_count=Count("products"))
    return render(
        request,
        "store/home.html",
        {"featured_products": featured_products, "categories": categories},
    )


def product_list(request):
    qs = Product.objects.filter(is_available=True).select_related("category")
    query = request.GET.get("q", "").strip()
    cat_slug = request.GET.get("category", "").strip()
    sort = request.GET.get("sort", "newest")

    if query:
        qs = qs.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(category__name__icontains=query))
    if cat_slug:
        qs = qs.filter(category__slug=cat_slug)

    if sort == "price_low":
        qs = qs.order_by("price")
    elif sort == "price_high":
        qs = qs.order_by("-price")
    else:
        qs = qs.order_by("-created_at")

    paginator = Paginator(qs, 9)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "store/product_list.html",
        {
            "page_obj": page_obj,
            "categories": Category.objects.all(),
            "search_query": query,
            "selected_category": cat_slug,
            "selected_sort": sort,
            "result_count": qs.count(),
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(Product.objects.select_related("category"), slug=slug)
    related = Product.objects.filter(category=product.category, is_available=True).exclude(pk=product.pk)[:4]
    return render(request, "store/product_detail.html", {"product": product, "related_products": related})


# ---------- Authentication & Profile ----------
def user_register(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = CustomerRegisterForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.save()
            CustomerProfile.objects.get_or_create(user=user)
            login(request, user)
            messages.success(request, "Welcome to ShopNest! Your account is ready.")
            return redirect("home")
    return render(request, "auth/register.html", {"form": form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect("admin_dashboard" if request.user.is_staff else "home")
    form = LoginForm(request, data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            next_url = request.GET.get("next")
            if next_url:
                return redirect(next_url)
            return redirect("admin_dashboard" if user.is_staff else "home")
        messages.error(request, "Invalid username or password.")
    return render(request, "auth/login.html", {"form": form})


@require_POST
@login_required
def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")


@login_required
def customer_profile(request):
    profile, _ = CustomerProfile.objects.get_or_create(user=request.user)
    form = CustomerProfileForm(request.POST or None, instance=profile, user=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile updated successfully.")
        return redirect("customer_profile")
    recent_orders = Order.objects.filter(customer=request.user)[:5]
    return render(request, "store/profile.html", {"form": form, "recent_orders": recent_orders})


# ---------- Cart & Checkout ----------
@login_required
def cart_view(request):
    items = CartItem.objects.filter(user=request.user).select_related("product", "product__category")
    subtotal = sum((item.line_total for item in items), Decimal("0.00"))
    return render(request, "store/cart.html", {"items": items, "subtotal": subtotal})


@login_required
@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if not product.in_stock:
        messages.error(request, f"'{product.name}' is currently out of stock.")
        return redirect("product_detail", slug=product.slug)

    try:
        qty = max(1, int(request.POST.get("quantity", 1)))
    except ValueError:
        qty = 1

    item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={"quantity": min(qty, product.stock_quantity)},
    )
    if not created:
        new_qty = item.quantity + qty
        if new_qty > product.stock_quantity:
            item.quantity = product.stock_quantity
            messages.warning(request, f"Only {product.stock_quantity} left in stock for '{product.name}'.")
        else:
            item.quantity = new_qty
            messages.success(request, f"Added '{product.name}' to your cart.")
        item.save()
    else:
        messages.success(request, f"Added '{product.name}' to your cart.")
    return redirect("cart_view")


@login_required
@require_POST
def cart_update(request, item_id):
    item = get_object_or_404(CartItem.objects.select_related("product"), pk=item_id, user=request.user)
    try:
        qty = int(request.POST.get("quantity", 1))
    except ValueError:
        qty = 1
    if qty <= 0:
        item.delete()
        messages.info(request, f"Removed '{item.product.name}' from cart.")
    elif qty > item.product.stock_quantity:
        item.quantity = item.product.stock_quantity
        item.save()
        messages.warning(request, f"Maximum available stock is {item.product.stock_quantity}.")
    else:
        item.quantity = qty
        item.save()
        messages.success(request, "Cart updated.")
    return redirect("cart_view")


@login_required
@require_POST
def cart_remove(request, item_id):
    item = get_object_or_404(CartItem, pk=item_id, user=request.user)
    item.delete()
    messages.info(request, "Item removed from cart.")
    return redirect("cart_view")


@login_required
def checkout(request):
    items = list(CartItem.objects.filter(user=request.user).select_related("product"))
    if not items:
        messages.warning(request, "Your cart is empty.")
        return redirect("product_list")

    profile, _ = CustomerProfile.objects.get_or_create(user=request.user)
    default_addr = ", ".join(p for p in [profile.address, profile.city, profile.pincode] if p)
    initial = {
        "customer_name": request.user.get_full_name() or request.user.username,
        "customer_email": request.user.email,
        "customer_phone": profile.phone,
        "delivery_address": default_addr,
    }
    form = CheckoutForm(request.POST or None, initial=initial)
    subtotal = sum((i.line_total for i in items), Decimal("0.00"))

    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            # Lock product rows and verify stock atomically
            total = Decimal("0.00")
            locked_items = []
            for item in items:
                product = Product.objects.select_for_update().get(pk=item.product_id)
                if not product.is_available or product.stock_quantity < item.quantity:
                    messages.error(
                        request,
                        f"Insufficient stock for '{product.name}' (available: {product.stock_quantity}).",
                    )
                    return redirect("cart_view")
                line_total = product.price * item.quantity
                total += line_total
                locked_items.append((product, item.quantity, line_total))

            order = Order.objects.create(
                customer=request.user,
                customer_name=form.cleaned_data["customer_name"],
                customer_email=form.cleaned_data["customer_email"],
                customer_phone=form.cleaned_data["customer_phone"],
                delivery_address=form.cleaned_data["delivery_address"],
                payment_method="Cash on Delivery",
                total_amount=total,
                status=Order.Status.PENDING,
            )
            for product, qty, line_total in locked_items:
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    product_name=product.name,
                    unit_price=product.price,
                    quantity=qty,
                    line_total=line_total,
                )
                product.stock_quantity -= qty
                product.save(update_fields=["stock_quantity"])

            CartItem.objects.filter(user=request.user).delete()

        messages.success(request, f"Order {order.order_number} placed successfully (Cash on Delivery)!")
        return redirect("order_detail", order_number=order.order_number)

    return render(request, "store/checkout.html", {"form": form, "items": items, "subtotal": subtotal})


@login_required
def order_history(request):
    orders = Order.objects.filter(customer=request.user).prefetch_related("items")
    return render(request, "store/order_history.html", {"orders": orders})


@login_required
def order_detail(request, order_number):
    order = get_object_or_404(
        Order.objects.prefetch_related("items"),
        order_number=order_number,
        customer=request.user,
    )
    return render(request, "store/order_detail.html", {"order": order})


# ---------- Store Administrator Panel ----------
@staff_required
def admin_dashboard(request):
    total_products = Product.objects.count()
    low_stock_products = Product.objects.filter(stock_quantity__lte=5).order_by("stock_quantity")[:5]
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status=Order.Status.PENDING).count()
    total_revenue = Order.objects.exclude(status=Order.Status.CANCELLED).aggregate(t=Sum("total_amount"))["t"] or Decimal("0.00")
    total_customers = User.objects.filter(is_staff=False).count()
    recent_orders = Order.objects.select_related("customer")[:6]
    return render(
        request,
        "admin_panel/dashboard.html",
        {
            "total_products": total_products,
            "low_stock_products": low_stock_products,
            "total_orders": total_orders,
            "pending_orders": pending_orders,
            "total_revenue": total_revenue,
            "total_customers": total_customers,
            "recent_orders": recent_orders,
        },
    )


@staff_required
def admin_products(request):
    products = Product.objects.select_related("category").all()
    return render(request, "admin_panel/products.html", {"products": products})


@staff_required
def admin_product_create(request):
    form = ProductForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        p = form.save()
        messages.success(request, f"Product '{p.name}' added.")
        return redirect("admin_products")
    return render(request, "admin_panel/product_form.html", {"form": form, "page_title": "Add Product"})


@staff_required
def admin_product_edit(request, pk):
    product = get_object_or_404(Product, pk=pk)
    form = ProductForm(request.POST or None, request.FILES or None, instance=product)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Product '{product.name}' updated.")
        return redirect("admin_products")
    return render(request, "admin_panel/product_form.html", {"form": form, "product": product, "page_title": "Edit Product"})


@staff_required
@require_POST
def admin_product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    name = product.name
    product.delete()
    messages.success(request, f"Product '{name}' deleted.")
    return redirect("admin_products")


@staff_required
def admin_categories(request):
    form = CategoryForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        cat = form.save()
        messages.success(request, f"Category '{cat.name}' added.")
        return redirect("admin_categories")
    categories = Category.objects.annotate(product_count=Count("products"))
    return render(request, "admin_panel/categories.html", {"categories": categories, "form": form})


@staff_required
@require_POST
def admin_category_delete(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    try:
        cat.delete()
        messages.success(request, f"Category '{cat.name}' deleted.")
    except ProtectedError:
        messages.error(request, f"Cannot delete '{cat.name}' while products belong to it.")
    return redirect("admin_categories")


@staff_required
def admin_orders(request):
    status_filter = request.GET.get("status", "").strip()
    orders = Order.objects.select_related("customer").all()
    if status_filter:
        orders = orders.filter(status=status_filter)
    return render(
        request,
        "admin_panel/orders.html",
        {"orders": orders, "status_choices": Order.Status.choices, "selected_status": status_filter},
    )


@staff_required
def admin_order_detail(request, pk):
    order = get_object_or_404(Order.objects.prefetch_related("items"), pk=pk)
    form = OrderStatusForm(request.POST or None, instance=order)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Order {order.order_number} status updated to {order.status}.")
        return redirect("admin_order_detail", pk=order.pk)
    return render(request, "admin_panel/order_detail.html", {"order": order, "form": form})


@staff_required
def admin_customers(request):
    customers = (
        User.objects.filter(is_staff=False)
        .annotate(order_count=Count("orders"), total_spent=Sum("orders__total_amount"))
        .order_by("-date_joined")
    )
    return render(request, "admin_panel/customers.html", {"customers": customers})
