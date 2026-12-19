"""Views for Task 2 — Student Management System."""
from functools import wraps

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, ProtectedError, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import (
    AcademicRecordForm,
    AdminLoginForm,
    AttendanceForm,
    DepartmentForm,
    StudentForm,
)
from .models import AcademicRecord, Attendance, Department, Student


def admin_required(view_func):
    """Require an authenticated staff/admin user."""

    @login_required(login_url="login")
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not request.user.is_staff:
            messages.error(request, "Admin access is required to view that page.")
            logout(request)
            return redirect("login")
        return view_func(request, *args, **kwargs)

    return _wrapped


def admin_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("dashboard")

    form = AdminLoginForm(request, data=request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            user = form.get_user()
            if not user.is_staff:
                messages.error(request, "Only administrator (staff) accounts can sign in here.")
            else:
                login(request, user)
                messages.success(request, f"Welcome back, {user.get_full_name() or user.username}!")
                next_url = request.GET.get("next") or "dashboard"
                return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "auth/login.html", {"form": form})


@require_POST
@login_required(login_url="login")
def admin_logout(request):
    logout(request)
    messages.info(request, "You have been signed out.")
    return redirect("login")


@admin_required
def dashboard(request):
    total_students = Student.objects.count()
    total_departments = Department.objects.count()
    total_attendance = Attendance.objects.count()
    total_academic_records = AcademicRecord.objects.count()

    department_counts = list(
        Department.objects.annotate(student_count=Count("students")).order_by("-student_count", "name")
    )
    for dept in department_counts:
        dept.percentage = (
            round((dept.student_count / total_students) * 100, 1) if total_students > 0 else 0
        )

    year_raw = {
        row["year_of_study"]: row["total"]
        for row in Student.objects.values("year_of_study").annotate(total=Count("id"))
    }
    year_counts = []
    for value, label in Student.YearOfStudy.choices:
        count = year_raw.get(value, 0)
        year_counts.append(
            {
                "year": value,
                "label": label,
                "count": count,
                "percentage": round((count / total_students) * 100, 1) if total_students > 0 else 0,
            }
        )

    recent_students = Student.objects.select_related("department").order_by("-created_at")[:6]

    context = {
        "total_students": total_students,
        "total_departments": total_departments,
        "total_attendance": total_attendance,
        "total_academic_records": total_academic_records,
        "department_counts": department_counts,
        "year_counts": year_counts,
        "recent_students": recent_students,
    }
    return render(request, "dashboard/index.html", context)


@admin_required
def student_list(request):
    query = request.GET.get("q", "").strip()
    dept_id = request.GET.get("department", "").strip()
    year = request.GET.get("year", "").strip()

    students_qs = Student.objects.select_related("department").all()

    if query:
        students_qs = students_qs.filter(
            Q(student_id__icontains=query)
            | Q(full_name__icontains=query)
            | Q(email__icontains=query)
            | Q(phone_number__icontains=query)
        )
    if dept_id.isdigit():
        students_qs = students_qs.filter(department_id=int(dept_id))
    if year.isdigit():
        students_qs = students_qs.filter(year_of_study=int(year))

    paginator = Paginator(students_qs, 10)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "departments": Department.objects.all(),
        "year_choices": Student.YearOfStudy.choices,
        "search_query": query,
        "selected_department": dept_id,
        "selected_year": year,
        "result_count": students_qs.count(),
    }
    return render(request, "students/student_list.html", context)


@admin_required
def student_create(request):
    if not Department.objects.exists():
        messages.warning(
            request,
            "Please add at least one department before registering students.",
        )
        return redirect("department_list")

    form = StudentForm(request.POST or None, request.FILES or None)
    if request.method == "POST":
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student '{student.full_name}' added successfully.")
            return redirect("student_detail", pk=student.pk)
        messages.error(request, "Please correct the highlighted errors below.")

    return render(
        request,
        "students/student_form.html",
        {"form": form, "page_title": "Add New Student", "submit_label": "Save Student"},
    )


@admin_required
def student_detail(request, pk):
    student = get_object_or_404(Student.objects.select_related("department"), pk=pk)
    attendance_records = student.attendance_records.all()
    academic_records = student.academic_records.all()

    attendance_form = AttendanceForm(student=student)
    academic_form = AcademicRecordForm(student=student)

    context = {
        "student": student,
        "attendance_records": attendance_records,
        "academic_records": academic_records,
        "attendance_summary": student.attendance_summary,
        "academic_summary": student.academic_summary,
        "attendance_form": attendance_form,
        "academic_form": academic_form,
    }
    return render(request, "students/student_detail.html", context)


@admin_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, request.FILES or None, instance=student)
    if request.method == "POST":
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Student '{student.full_name}' updated successfully.")
            return redirect("student_detail", pk=student.pk)
        messages.error(request, "Please correct the highlighted errors below.")

    return render(
        request,
        "students/student_form.html",
        {
            "form": form,
            "student": student,
            "page_title": f"Edit Student — {student.full_name}",
            "submit_label": "Update Student",
        },
    )


@admin_required
def student_delete(request, pk):
    student = get_object_or_404(Student.objects.select_related("department"), pk=pk)
    if request.method == "POST":
        name = student.full_name
        student.delete()
        messages.success(request, f"Student '{name}' was deleted.")
        return redirect("student_list")
    return render(request, "students/student_confirm_delete.html", {"student": student})


@admin_required
@require_POST
def attendance_add(request, student_pk):
    student = get_object_or_404(Student, pk=student_pk)
    form = AttendanceForm(request.POST, student=student)
    if form.is_valid():
        record = form.save(commit=False)
        record.student = student
        record.save()
        messages.success(request, f"Attendance recorded for {record.date}.")
    else:
        for errors in form.errors.values():
            for err in errors:
                messages.error(request, err)
    return redirect("student_detail", pk=student.pk)


@admin_required
@require_POST
def attendance_delete(request, pk):
    record = get_object_or_404(Attendance, pk=pk)
    student_pk = record.student_id
    record.delete()
    messages.success(request, "Attendance record deleted.")
    return redirect("student_detail", pk=student_pk)


@admin_required
@require_POST
def academic_add(request, student_pk):
    student = get_object_or_404(Student, pk=student_pk)
    form = AcademicRecordForm(request.POST, student=student)
    if form.is_valid():
        record = form.save(commit=False)
        record.student = student
        record.save()
        messages.success(request, f"Academic record '{record.subject_code}' added.")
    else:
        for errors in form.errors.values():
            for err in errors:
                messages.error(request, err)
    return redirect("student_detail", pk=student.pk)


@admin_required
@require_POST
def academic_delete(request, pk):
    record = get_object_or_404(AcademicRecord, pk=pk)
    student_pk = record.student_id
    record.delete()
    messages.success(request, "Academic record deleted.")
    return redirect("student_detail", pk=student_pk)


@admin_required
def department_list(request):
    form = DepartmentForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            dept = form.save()
            messages.success(request, f"Department '{dept.name}' added.")
            return redirect("department_list")
        messages.error(request, "Please fix the errors in the department form.")

    departments = Department.objects.annotate(student_count=Count("students")).order_by("name")
    return render(
        request,
        "departments/department_list.html",
        {"departments": departments, "form": form},
    )


@admin_required
@require_POST
def department_delete(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    try:
        name = dept.name
        dept.delete()
        messages.success(request, f"Department '{name}' deleted.")
    except ProtectedError:
        messages.error(
            request,
            f"Cannot delete '{dept.name}' because students are still assigned to it.",
        )
    return redirect("department_list")
