# Task 4 — E-Commerce Website (ShopNest)

A full-stack online shopping web application built with HTML5, CSS3, JavaScript, Bootstrap 5, Python, Django, and MySQL for the **Auspify Full Stack Development Internship**.

## Features

- **Customer Storefront:** Home page, product catalog with search, category filter, and price sorting, product details, related products, and responsive cards.
- **Shopping Cart & Checkout:** Persistent MySQL cart (add, update quantity, remove), atomic stock validation and inventory decrement on checkout, **Cash on Delivery (COD)** payment mode, order history, order detail view, and customer profile.
- **Store Admin Panel (`/store-admin/`):** Dashboard with revenue/order/customer stats and low-stock alerts, full product & inventory CRUD, category management, order status workflow (`Pending → Confirmed → Shipped → Delivered / Cancelled`), and customer directory.

> **Payment Note:** Only **Cash on Delivery** is enabled as a real working payment option. No unverified online payment gateway is mocked or claimed.

## Demo Accounts (Local Development)

| Role | Username | Password |
| :--- | :--- | :--- |
| **Store Admin (Superuser)** | `admin` | `Admin@2026!SHOP` |
| **Customer** | `customer` | `Shop@2026!CUST` |

## Setup Instructions (Windows PowerShell)

```powershell
cd d:\AUSPIFY_FULL_STACK_INTERNSHIP\TASK_4_ECOMMERCE_WEBSITE\2_SOURCE_CODE
& "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p -e "source database/init_mysql.sql"
Copy-Item .env.example .env
notepad .env
python manage.py migrate
python manage.py seed_store_data
python manage.py test backend.store
python manage.py runserver 127.0.0.1:8002
```

## Screenshots Captured (`../1_SCREENSHOTS/`)

- [x] `01_home_light.png`
- [x] `02_home_dark.png`
- [x] `03_products_catalog.png`
- [x] `04_order_history.png`
- [x] `05_admin_dashboard.png`
- [x] `06_admin_products.png`
- [x] `07_admin_orders.png`
- [x] `08_mobile_home.png`
- [x] `09_product_detail.png`
- [x] `10_shopping_cart.png`
- [x] `11_checkout_cod.png`
- [x] `12_mysql_tables.png`
