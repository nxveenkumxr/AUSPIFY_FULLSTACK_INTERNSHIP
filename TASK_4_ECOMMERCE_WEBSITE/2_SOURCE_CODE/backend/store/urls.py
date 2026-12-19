from django.urls import path

from . import views

urlpatterns = [
    # Storefront
    path("", views.home, name="home"),
    path("products/", views.product_list, name="product_list"),
    path("products/<slug:slug>/", views.product_detail, name="product_detail"),
    # Auth & Profile
    path("register/", views.user_register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("profile/", views.customer_profile, name="customer_profile"),
    # Cart & Checkout
    path("cart/", views.cart_view, name="cart_view"),
    path("cart/add/<int:product_id>/", views.cart_add, name="cart_add"),
    path("cart/update/<int:item_id>/", views.cart_update, name="cart_update"),
    path("cart/remove/<int:item_id>/", views.cart_remove, name="cart_remove"),
    path("checkout/", views.checkout, name="checkout"),
    path("orders/", views.order_history, name="order_history"),
    path("orders/<str:order_number>/", views.order_detail, name="order_detail"),
    # Store Admin Panel
    path("store-admin/", views.admin_dashboard, name="admin_dashboard"),
    path("store-admin/products/", views.admin_products, name="admin_products"),
    path("store-admin/products/add/", views.admin_product_create, name="admin_product_create"),
    path("store-admin/products/<int:pk>/edit/", views.admin_product_edit, name="admin_product_edit"),
    path("store-admin/products/<int:pk>/delete/", views.admin_product_delete, name="admin_product_delete"),
    path("store-admin/categories/", views.admin_categories, name="admin_categories"),
    path("store-admin/categories/<int:pk>/delete/", views.admin_category_delete, name="admin_category_delete"),
    path("store-admin/orders/", views.admin_orders, name="admin_orders"),
    path("store-admin/orders/<int:pk>/", views.admin_order_detail, name="admin_order_detail"),
    path("store-admin/customers/", views.admin_customers, name="admin_customers"),
]
