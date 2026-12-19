"""Views for Task 3 — Expense Tracker Web Application."""
import calendar
import json
from datetime import date
from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, ProtectedError, Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import CategoryForm, TransactionForm, UserLoginForm, UserRegisterForm
from .models import Category, Transaction, seed_default_categories


def _sum_amount(qs) -> Decimal:
    return qs.aggregate(total=Sum("amount"))["total"] or Decimal("0.00")


def _month_bounds(year: int, month: int) -> tuple[date, date]:
    last_day = calendar.monthrange(year, month)[1]
    return date(year, month, 1), date(year, month, last_day)


def _shift_month(year: int, month: int, delta: int) -> tuple[int, int]:
    total = year * 12 + (month - 1) + delta
    return total // 12, (total % 12) + 1


def user_register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = UserRegisterForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.save()
            seed_default_categories(user)
            login(request, user)
            messages.success(request, "Account created! Default categories have been added for you.")
            return redirect("dashboard")
        messages.error(request, "Please fix the highlighted errors below.")
    return render(request, "auth/register.html", {"form": form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = UserLoginForm(request, data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.first_name or user.username}!")
            return redirect(request.GET.get("next") or "dashboard")
        messages.error(request, "Invalid username or password.")
    return render(request, "auth/login.html", {"form": form})


@require_POST
@login_required
def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("login")


@login_required
def dashboard(request):
    today = timezone.localdate()
    all_tx = Transaction.objects.filter(user=request.user)

    total_income = _sum_amount(all_tx.filter(transaction_type=Transaction.TransactionType.INCOME))
    total_expenses = _sum_amount(all_tx.filter(transaction_type=Transaction.TransactionType.EXPENSE))
    current_balance = total_income - total_expenses

    m_start, m_end = _month_bounds(today.year, today.month)
    month_tx = all_tx.filter(transaction_date__range=(m_start, m_end))
    monthly_income = _sum_amount(month_tx.filter(transaction_type=Transaction.TransactionType.INCOME))
    monthly_expenses = _sum_amount(month_tx.filter(transaction_type=Transaction.TransactionType.EXPENSE))
    monthly_savings = monthly_income - monthly_expenses

    # Category-wise expense breakdown (current month; fallback to all time if empty)
    cat_source = month_tx.filter(transaction_type=Transaction.TransactionType.EXPENSE)
    cat_label_scope = f"{calendar.month_name[today.month]} {today.year}"
    if not cat_source.exists():
        cat_source = all_tx.filter(transaction_type=Transaction.TransactionType.EXPENSE)
        cat_label_scope = "All Time"

    cat_rows = list(
        cat_source.values("category__name", "category__color")
        .annotate(total=Sum("amount"))
        .order_by("-total")
    )
    cat_total = sum((r["total"] for r in cat_rows), Decimal("0.00"))
    category_breakdown = [
        {
            "name": r["category__name"],
            "color": r["category__color"],
            "total": float(r["total"]),
            "percentage": round(float((r["total"] / cat_total) * 100), 1) if cat_total > 0 else 0.0,
        }
        for r in cat_rows
    ]

    # Last 6 months trend
    trend_labels = []
    trend_income = []
    trend_expense = []
    for offset in range(-5, 1):
        y, m = _shift_month(today.year, today.month, offset)
        s_date, e_date = _month_bounds(y, m)
        qs = all_tx.filter(transaction_date__range=(s_date, e_date))
        trend_labels.append(f"{calendar.month_abbr[m]} {str(y)[-2:]}")
        trend_income.append(float(_sum_amount(qs.filter(transaction_type=Transaction.TransactionType.INCOME))))
        trend_expense.append(float(_sum_amount(qs.filter(transaction_type=Transaction.TransactionType.EXPENSE))))

    recent_transactions = all_tx.select_related("category")[:7]

    context = {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "current_balance": current_balance,
        "monthly_income": monthly_income,
        "monthly_expenses": monthly_expenses,
        "monthly_savings": monthly_savings,
        "current_month_label": f"{calendar.month_name[today.month]} {today.year}",
        "cat_label_scope": cat_label_scope,
        "category_breakdown": category_breakdown,
        "category_chart_json": json.dumps(category_breakdown),
        "trend_chart_json": json.dumps(
            {
                "labels": trend_labels,
                "income": trend_income,
                "expense": trend_expense,
            }
        ),
        "recent_transactions": recent_transactions,
    }
    return render(request, "dashboard/index.html", context)


@login_required
def transaction_list(request):
    qs = Transaction.objects.filter(user=request.user).select_related("category")
    query = request.GET.get("q", "").strip()
    t_type = request.GET.get("type", "").strip()
    cat_id = request.GET.get("category", "").strip()
    method = request.GET.get("method", "").strip()
    start_date = request.GET.get("start_date", "").strip()
    end_date = request.GET.get("end_date", "").strip()

    if query:
        qs = qs.filter(
            Q(description__icontains=query)
            | Q(category__name__icontains=query)
            | Q(payment_method__icontains=query)
        )
    if t_type in {"Income", "Expense"}:
        qs = qs.filter(transaction_type=t_type)
    if cat_id.isdigit():
        qs = qs.filter(category_id=int(cat_id))
    if method:
        qs = qs.filter(payment_method=method)
    if start_date:
        qs = qs.filter(transaction_date__gte=start_date)
    if end_date:
        qs = qs.filter(transaction_date__lte=end_date)

    filtered_income = _sum_amount(qs.filter(transaction_type=Transaction.TransactionType.INCOME))
    filtered_expense = _sum_amount(qs.filter(transaction_type=Transaction.TransactionType.EXPENSE))

    paginator = Paginator(qs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "result_count": qs.count(),
        "filtered_income": filtered_income,
        "filtered_expense": filtered_expense,
        "filtered_net": filtered_income - filtered_expense,
        "categories": Category.objects.filter(user=request.user),
        "payment_methods": Transaction.PaymentMethod.choices,
        "filters": {
            "q": query,
            "type": t_type,
            "category": cat_id,
            "method": method,
            "start_date": start_date,
            "end_date": end_date,
        },
    }
    return render(request, "transactions/transaction_list.html", context)


@login_required
def transaction_create(request, preset_type=None):
    if preset_type not in {None, "Income", "Expense"}:
        preset_type = None
    form = TransactionForm(
        request.POST or None,
        user=request.user,
        fixed_type=preset_type if request.method == "GET" else None,
    )
    if request.method == "POST":
        if form.is_valid():
            tx = form.save(commit=False)
            tx.user = request.user
            tx.save()
            messages.success(request, f"{tx.transaction_type} of ₹{tx.amount} added.")
            return redirect("transaction_list")
        messages.error(request, "Please correct the highlighted errors.")

    categories_json = json.dumps(
        list(Category.objects.filter(user=request.user).values("id", "name", "category_type"))
    )
    title = f"Add {preset_type}" if preset_type else "Add Transaction"
    return render(
        request,
        "transactions/transaction_form.html",
        {
            "form": form,
            "page_title": title,
            "submit_label": "Save Transaction",
            "categories_json": categories_json,
        },
    )


@login_required
def transaction_edit(request, pk):
    tx = get_object_or_404(Transaction, pk=pk, user=request.user)
    form = TransactionForm(request.POST or None, instance=tx, user=request.user)
    if request.method == "POST":
        if form.is_valid():
            tx = form.save()
            messages.success(request, "Transaction updated successfully.")
            return redirect("transaction_list")
        messages.error(request, "Please correct the highlighted errors.")

    categories_json = json.dumps(
        list(Category.objects.filter(user=request.user).values("id", "name", "category_type"))
    )
    return render(
        request,
        "transactions/transaction_form.html",
        {
            "form": form,
            "tx": tx,
            "page_title": "Edit Transaction",
            "submit_label": "Update Transaction",
            "categories_json": categories_json,
        },
    )


@login_required
def transaction_delete(request, pk):
    tx = get_object_or_404(Transaction.objects.select_related("category"), pk=pk, user=request.user)
    if request.method == "POST":
        tx.delete()
        messages.success(request, "Transaction deleted.")
        return redirect("transaction_list")
    return render(request, "transactions/transaction_confirm_delete.html", {"tx": tx})


@login_required
def category_list(request):
    form = CategoryForm(request.POST or None, user=request.user)
    if request.method == "POST":
        if form.is_valid():
            cat = form.save(commit=False)
            cat.user = request.user
            cat.save()
            messages.success(request, f"Category '{cat.name}' added.")
            return redirect("category_list")
        messages.error(request, "Please fix the errors in the category form.")

    categories = Category.objects.filter(user=request.user).annotate(tx_count=Count("transactions"))
    return render(
        request,
        "categories/category_list.html",
        {"categories": categories, "form": form},
    )


@login_required
def category_edit(request, pk):
    cat = get_object_or_404(Category, pk=pk, user=request.user)
    form = CategoryForm(request.POST or None, instance=cat, user=request.user)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            messages.success(request, "Category updated.")
            return redirect("category_list")
    return render(request, "categories/category_edit.html", {"form": form, "category": cat})


@login_required
@require_POST
def category_delete(request, pk):
    cat = get_object_or_404(Category, pk=pk, user=request.user)
    try:
        name = cat.name
        cat.delete()
        messages.success(request, f"Category '{name}' deleted.")
    except ProtectedError:
        messages.error(
            request,
            f"Cannot delete '{cat.name}' because transactions are linked to it.",
        )
    return redirect("category_list")


@login_required
def monthly_report(request):
    today = timezone.localdate()
    try:
        selected_year = int(request.GET.get("year", today.year))
        selected_month = int(request.GET.get("month", today.month))
        if not (1 <= selected_month <= 12) or not (2000 <= selected_year <= 2100):
            raise ValueError
    except ValueError:
        selected_year, selected_month = today.year, today.month

    s_date, e_date = _month_bounds(selected_year, selected_month)
    qs = Transaction.objects.filter(
        user=request.user,
        transaction_date__range=(s_date, e_date),
    ).select_related("category")

    income = _sum_amount(qs.filter(transaction_type=Transaction.TransactionType.INCOME))
    expense = _sum_amount(qs.filter(transaction_type=Transaction.TransactionType.EXPENSE))
    net = income - expense
    savings_rate = round(float((net / income) * 100), 1) if income > 0 else 0.0

    cat_rows = list(
        qs.filter(transaction_type=Transaction.TransactionType.EXPENSE)
        .values("category__name", "category__color")
        .annotate(total=Sum("amount"), count=Count("id"))
        .order_by("-total")
    )
    expense_summary = [
        {
            "name": r["category__name"],
            "color": r["category__color"],
            "total": r["total"],
            "count": r["count"],
            "percentage": round(float((r["total"] / expense) * 100), 1) if expense > 0 else 0.0,
        }
        for r in cat_rows
    ]

    method_rows = list(
        qs.filter(transaction_type=Transaction.TransactionType.EXPENSE)
        .values("payment_method")
        .annotate(total=Sum("amount"), count=Count("id"))
        .order_by("-total")
    )

    months = [(i, calendar.month_name[i]) for i in range(1, 13)]
    years = list(range(today.year - 3, today.year + 2))

    context = {
        "selected_year": selected_year,
        "selected_month": selected_month,
        "period_label": f"{calendar.month_name[selected_month]} {selected_year}",
        "months": months,
        "years": years,
        "income": income,
        "expense": expense,
        "net": net,
        "savings_rate": savings_rate,
        "expense_summary": expense_summary,
        "method_rows": method_rows,
        "transactions": qs,
        "expense_chart_json": json.dumps(
            [
                {"name": item["name"], "color": item["color"], "total": float(item["total"])}
                for item in expense_summary
            ]
        ),
    }
    return render(request, "reports/monthly_report.html", context)
