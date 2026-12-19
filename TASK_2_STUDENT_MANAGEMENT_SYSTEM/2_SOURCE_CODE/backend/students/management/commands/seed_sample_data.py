"""Optional idempotent sample data loader for Student Management System."""
from datetime import date, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils import timezone

from backend.students.models import AcademicRecord, Attendance, Department, Student


class Command(BaseCommand):
    help = "Seeds sample departments, students, attendance, and academic records (idempotent)."

    def handle(self, *args, **options):
        departments_data = [
            ("CSE", "Computer Science & Engineering", "Software engineering, AI, and systems."),
            ("ECE", "Electronics & Communication", "Embedded systems, VLSI, and networking."),
            ("ME", "Mechanical Engineering", "Thermodynamics, robotics, and design."),
            ("MBA", "Master of Business Administration", "Finance, marketing, and operations."),
        ]
        departments = {}
        for code, name, desc in departments_data:
            dept, _ = Department.objects.get_or_create(
                code=code,
                defaults={"name": name, "description": desc},
            )
            departments[code] = dept

        today = timezone.localdate()
        students_data = [
            {
                "student_id": "STU-2026-001",
                "full_name": "Aarav Sharma",
                "email": "aarav.sharma@example.edu",
                "phone_number": "+91 98765 43210",
                "gender": Student.Gender.MALE,
                "date_of_birth": date(2004, 5, 14),
                "department": departments["CSE"],
                "year_of_study": 3,
                "address": "12 MG Road, Bengaluru, Karnataka",
                "admission_date": date(2024, 8, 1),
            },
            {
                "student_id": "STU-2026-002",
                "full_name": "Priya Nair",
                "email": "priya.nair@example.edu",
                "phone_number": "+91 98123 45678",
                "gender": Student.Gender.FEMALE,
                "date_of_birth": date(2005, 2, 22),
                "department": departments["CSE"],
                "year_of_study": 2,
                "address": "45 Marine Drive, Kochi, Kerala",
                "admission_date": date(2025, 8, 5),
            },
            {
                "student_id": "STU-2026-003",
                "full_name": "Rohan Verma",
                "email": "rohan.verma@example.edu",
                "phone_number": "+91 97654 32109",
                "gender": Student.Gender.MALE,
                "date_of_birth": date(2003, 11, 9),
                "department": departments["ECE"],
                "year_of_study": 4,
                "address": "8 Civil Lines, Jaipur, Rajasthan",
                "admission_date": date(2023, 7, 25),
            },
            {
                "student_id": "STU-2026-004",
                "full_name": "Ananya Iyer",
                "email": "ananya.iyer@example.edu",
                "phone_number": "+91 98450 11223",
                "gender": Student.Gender.FEMALE,
                "date_of_birth": date(2006, 1, 18),
                "department": departments["ME"],
                "year_of_study": 1,
                "address": "77 Anna Nagar, Chennai, Tamil Nadu",
                "admission_date": date(2026, 8, 10),
            },
            {
                "student_id": "STU-2026-005",
                "full_name": "Kabir Mehta",
                "email": "kabir.mehta@example.edu",
                "phone_number": "+91 99200 33445",
                "gender": Student.Gender.MALE,
                "date_of_birth": date(2004, 9, 30),
                "department": departments["MBA"],
                "year_of_study": 2,
                "address": "21 Koregaon Park, Pune, Maharashtra",
                "admission_date": date(2025, 7, 15),
            },
        ]

        created_count = 0
        for item in students_data:
            student, created = Student.objects.get_or_create(
                student_id=item["student_id"],
                defaults=item,
            )
            if created:
                created_count += 1

            for offset, status in enumerate(
                [Attendance.Status.PRESENT, Attendance.Status.PRESENT, Attendance.Status.LATE, Attendance.Status.ABSENT]
            ):
                Attendance.objects.get_or_create(
                    student=student,
                    date=today - timedelta(days=offset),
                    defaults={"status": status, "remarks": "" if status != Attendance.Status.ABSENT else "Informed leave"},
                )

            AcademicRecord.objects.get_or_create(
                student=student,
                semester=1,
                subject_code="GEN101",
                defaults={
                    "subject_name": "Foundation Mathematics",
                    "marks_obtained": Decimal("84.00"),
                    "max_marks": Decimal("100.00"),
                },
            )
            AcademicRecord.objects.get_or_create(
                student=student,
                semester=1,
                subject_code="GEN102",
                defaults={
                    "subject_name": "Professional Communication",
                    "marks_obtained": Decimal("91.00"),
                    "max_marks": Decimal("100.00"),
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"Sample data ready: {Department.objects.count()} departments, "
                f"{Student.objects.count()} total students ({created_count} newly added)."
            )
        )
