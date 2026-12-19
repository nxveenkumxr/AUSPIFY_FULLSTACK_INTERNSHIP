# Task 3 — Expense Tracker Web Application (FinTrack)

A personal finance management application built with HTML5, CSS3, JavaScript, Bootstrap 5, Python, Django, and MySQL for the **Auspify Full Stack Development Internship**.

## Features

- **User Authentication:** Registration (auto-seeds default Income & Expense categories), login, and logout with Django password hashing.
- **Strict User Isolation:** Every category and transaction belongs strictly to the logged-in user; users cannot view, edit, or delete another user's records.
- **Financial Dashboard:** Current balance, total income/expenses, current month income/expenses, 6-month Income vs Expense bar chart (pure HTML5 Canvas JS), category-wise expense donut chart, and recent transactions.
- **Transactions CRUD:** Add Income, Add Expense, edit transactions, and delete with confirmation. Includes dynamic category filtering by type.
- **Search & Filters:** Search by description/category/payment method, filter by type, category, payment method, and date range, with filtered totals and pagination.
- **Category Management:** Create, edit, and delete categories with color tags; protected delete prevents removing categories linked to transactions.
- **Monthly Financial Reports:** Select any month/year to view income, expenses, net savings, savings rate, category-wise expense distribution, printable layout, and full transaction list.

## Technologies Used

- HTML5, CSS3, JavaScript (HTML5 Canvas charts), Bootstrap 5, Bootstrap Icons
- Python 3.12+, Django
- MySQL 8.0 (`auspify_expense_tracker`) via `mysqlclient` and Django ORM

## Setup Instructions (Windows PowerShell)

```powershell
cd d:\AUSPIFY_FULL_STACK_INTERNSHIP\TASK_3_EXPENSE_TRACKER\2_SOURCE_CODE

# 1. Create MySQL database
& "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p -e "source database/init_mysql.sql"

# 2. Configure .env
Copy-Item .env.example .env
notepad .env

# 3. Migrate & seed demo data
python manage.py migrate
python manage.py seed_demo_finance

# 4. Run tests on MySQL
python manage.py test backend.tracker

# 5. Start server (port 8001 if Task 2 is running on 8000)
python manage.py runserver 127.0.0.1:8001
```

## Demo Login Accounts (Local Development)

- **Standard User:** `demo_user` / `Demo@2026!EXP`
- **Admin (Django Admin):** `admin` / `Admin@2026!EXP`

## Screenshots Captured (`../1_SCREENSHOTS/`)

- [x] `01_login_page.png`
- [x] `02_register_page.png`
- [x] `03_dashboard_charts_light.png`
- [x] `04_dashboard_charts_dark.png`
- [x] `05_transactions_history.png`
- [x] `06_categories.png`
- [x] `07_monthly_report.png`
- [x] `08_mobile_dashboard.png`
- [x] `09_add_income_expense.png`
- [x] `10_mysql_tables.png`
