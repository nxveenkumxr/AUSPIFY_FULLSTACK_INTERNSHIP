"""Automated tests for Task 2 — Student Management System."""
from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import AcademicRecord, Attendance, Department, Student


class StudentManagementSystemTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser(
            username="admin_test",
            email="admin@example.edu",
            password="StrongTestPassword!123",
        )
        self.regular_user = User.objects.create_user(
            username="regular_user",
            email="user@example.edu",
            password="StrongTestPassword!123",
        )
        self.dept_cse = Department.objects.create(code="CSE", name="Computer Science")
        self.dept_ece = Department.objects.create(code="ECE", name="Electronics")
        self.student = Student.objects.create(
            student_id="STU-2026-101",
            full_name="Test Student",
            email="student101@example.edu",
            phone_number="+91 98765 00001",
            gender=Student.Gender.FEMALE,
            date_of_birth=date(2004, 4, 12),
            department=self.dept_cse,
            year_of_study=2,
            address="123 Campus Road",
            admission_date=date(2025, 8, 1),
        )

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('dashboard')}")

    def test_non_staff_user_denied(self):
        self.client.force_login(self.regular_user)
        response = self.client.get(reverse("dashboard"))
        self.assertRedirects(response, reverse("login"))

    def test_dashboard_renders_counts(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_students"], 1)
        self.assertEqual(response.context["total_departments"], 2)

    def test_student_crud_workflow(self):
        self.client.force_login(self.admin)

        # Create
        create_resp = self.client.post(
            reverse("student_create"),
            {
                "student_id": "stu-2026-102",
                "full_name": "New Learner",
                "email": "learner102@example.edu",
                "phone_number": "+91 90000 11111",
                "gender": Student.Gender.MALE,
                "date_of_birth": "2005-03-10",
                "department": self.dept_ece.pk,
                "year_of_study": 1,
                "admission_date": "2026-08-01",
                "address": "45 Hostel Block A",
            },
        )
        new_student = Student.objects.get(student_id="STU-2026-102")
        self.assertRedirects(create_resp, reverse("student_detail", args=[new_student.pk]))

        # Update
        edit_resp = self.client.post(
            reverse("student_edit", args=[new_student.pk]),
            {
                "student_id": "STU-2026-102",
                "full_name": "Updated Learner",
                "email": "learner102@example.edu",
                "phone_number": "+91 90000 11111",
                "gender": Student.Gender.MALE,
                "date_of_birth": "2005-03-10",
                "department": self.dept_ece.pk,
                "year_of_study": 2,
                "admission_date": "2026-08-01",
                "address": "45 Hostel Block B",
            },
        )
        self.assertRedirects(edit_resp, reverse("student_detail", args=[new_student.pk]))
        new_student.refresh_from_db()
        self.assertEqual(new_student.full_name, "Updated Learner")
        self.assertEqual(new_student.year_of_study, 2)

        # Delete
        del_resp = self.client.post(reverse("student_delete", args=[new_student.pk]))
        self.assertRedirects(del_resp, reverse("student_list"))
        self.assertFalse(Student.objects.filter(pk=new_student.pk).exists())

    def test_search_and_filters(self):
        self.client.force_login(self.admin)
        Student.objects.create(
            student_id="STU-2026-103",
            full_name="Meera Krishnan",
            email="meera@example.edu",
            phone_number="+91 91111 22222",
            gender=Student.Gender.FEMALE,
            date_of_birth=date(2003, 7, 1),
            department=self.dept_ece,
            year_of_study=4,
            address="88 South Street",
            admission_date=date(2023, 8, 1),
        )
        resp = self.client.get(reverse("student_list"), {"q": "Meera"})
        self.assertEqual(resp.context["result_count"], 1)
        resp_dept = self.client.get(reverse("student_list"), {"department": self.dept_cse.pk})
        self.assertEqual(resp_dept.context["result_count"], 1)
        resp_year = self.client.get(reverse("student_list"), {"year": "4"})
        self.assertEqual(resp_year.context["result_count"], 1)

    def test_attendance_and_academic_records(self):
        self.client.force_login(self.admin)
        self.client.post(
            reverse("attendance_add", args=[self.student.pk]),
            {"date": "2026-12-10", "status": Attendance.Status.PRESENT, "remarks": ""},
        )
        self.client.post(
            reverse("attendance_add", args=[self.student.pk]),
            {"date": "2026-12-11", "status": Attendance.Status.ABSENT, "remarks": "Sick"},
        )
        # Duplicate date should be rejected
        self.client.post(
            reverse("attendance_add", args=[self.student.pk]),
            {"date": "2026-12-10", "status": Attendance.Status.LATE, "remarks": ""},
        )
        summary = self.student.attendance_summary
        self.assertEqual(summary["total"], 2)
        self.assertEqual(summary["percentage"], 50.0)

        self.client.post(
            reverse("academic_add", args=[self.student.pk]),
            {
                "semester": 1,
                "subject_code": "CS101",
                "subject_name": "Programming",
                "marks_obtained": "88.00",
                "max_marks": "100.00",
            },
        )
        rec = AcademicRecord.objects.get(student=self.student, subject_code="CS101")
        self.assertEqual(rec.grade, "A")
        self.assertEqual(self.student.academic_summary["percentage"], 88.0)

    def test_department_delete_protected_with_students(self):
        self.client.force_login(self.admin)
        self.client.post(reverse("department_delete", args=[self.dept_cse.pk]))
        self.assertTrue(Department.objects.filter(pk=self.dept_cse.pk).exists())
