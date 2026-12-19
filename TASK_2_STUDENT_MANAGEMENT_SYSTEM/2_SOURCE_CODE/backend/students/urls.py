"""URL routes for Student Management System."""
from django.urls import path

from . import views

urlpatterns = [
    path("login/", views.admin_login, name="login"),
    path("logout/", views.admin_logout, name="logout"),
    path("", views.dashboard, name="dashboard"),
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.student_create, name="student_create"),
    path("students/<int:pk>/", views.student_detail, name="student_detail"),
    path("students/<int:pk>/edit/", views.student_edit, name="student_edit"),
    path("students/<int:pk>/delete/", views.student_delete, name="student_delete"),
    path("students/<int:student_pk>/attendance/add/", views.attendance_add, name="attendance_add"),
    path("attendance/<int:pk>/delete/", views.attendance_delete, name="attendance_delete"),
    path("students/<int:student_pk>/academics/add/", views.academic_add, name="academic_add"),
    path("academics/<int:pk>/delete/", views.academic_delete, name="academic_delete"),
    path("departments/", views.department_list, name="department_list"),
    path("departments/<int:pk>/delete/", views.department_delete, name="department_delete"),
]
