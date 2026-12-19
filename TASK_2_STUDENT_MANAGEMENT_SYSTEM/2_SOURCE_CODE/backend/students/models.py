"""Database models for Task 2 — Student Management System."""
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, RegexValidator
from django.db import models
from django.utils import timezone


phone_validator = RegexValidator(
    regex=r"^\+?[0-9\s\-()]{7,20}$",
    message="Enter a valid phone number (7–20 digits, optional +, spaces, or dashes).",
)


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self) -> str:
        return f"{self.name} ({self.code})"


class Student(models.Model):
    class Gender(models.TextChoices):
        MALE = "Male", "Male"
        FEMALE = "Female", "Female"
        OTHER = "Other", "Other"

    class YearOfStudy(models.IntegerChoices):
        FIRST = 1, "1st Year"
        SECOND = 2, "2nd Year"
        THIRD = 3, "3rd Year"
        FOURTH = 4, "4th Year"

    student_id = models.CharField(
        max_length=30,
        unique=True,
        help_text="Unique identifier such as STU-2026-001.",
    )
    full_name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, validators=[phone_validator])
    gender = models.CharField(max_length=10, choices=Gender.choices)
    date_of_birth = models.DateField()
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="students",
    )
    year_of_study = models.PositiveSmallIntegerField(choices=YearOfStudy.choices)
    address = models.TextField()
    profile_image = models.ImageField(
        upload_to="students/profiles/",
        blank=True,
        null=True,
    )
    admission_date = models.DateField(default=timezone.localdate)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at", "full_name"]
        indexes = [
            models.Index(fields=["student_id"]),
            models.Index(fields=["department", "year_of_study"]),
        ]

    def clean(self) -> None:
        super().clean()
        today = timezone.localdate()
        if self.date_of_birth and self.date_of_birth >= today:
            raise ValidationError({"date_of_birth": "Date of birth must be in the past."})
        if self.admission_date and self.date_of_birth and self.admission_date <= self.date_of_birth:
            raise ValidationError(
                {"admission_date": "Admission date must be after the date of birth."}
            )

    @property
    def initials(self) -> str:
        parts = [p for p in self.full_name.strip().split() if p]
        if not parts:
            return "ST"
        if len(parts) == 1:
            return parts[0][:2].upper()
        return f"{parts[0][0]}{parts[-1][0]}".upper()

    @property
    def attendance_summary(self) -> dict:
        records = self.attendance_records.all()
        total = records.count()
        present = records.filter(status=Attendance.Status.PRESENT).count()
        late = records.filter(status=Attendance.Status.LATE).count()
        absent = records.filter(status=Attendance.Status.ABSENT).count()
        effective_present = present + late
        percentage = round((effective_present / total) * 100, 1) if total > 0 else 0.0
        return {
            "total": total,
            "present": present,
            "late": late,
            "absent": absent,
            "percentage": percentage,
        }

    @property
    def academic_summary(self) -> dict:
        records = self.academic_records.all()
        total_subjects = records.count()
        total_obtained = sum((r.marks_obtained for r in records), Decimal("0"))
        total_max = sum((r.max_marks for r in records), Decimal("0"))
        percentage = (
            round(float((total_obtained / total_max) * 100), 1)
            if total_max > 0
            else 0.0
        )
        return {
            "total_subjects": total_subjects,
            "total_obtained": total_obtained,
            "total_max": total_max,
            "percentage": percentage,
        }

    def __str__(self) -> str:
        return f"{self.student_id} - {self.full_name}"


class Attendance(models.Model):
    class Status(models.TextChoices):
        PRESENT = "Present", "Present"
        ABSENT = "Absent", "Absent"
        LATE = "Late", "Late"

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="attendance_records",
    )
    date = models.DateField(default=timezone.localdate)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PRESENT,
    )
    remarks = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-id"]
        constraints = [
            models.UniqueConstraint(
                fields=["student", "date"],
                name="unique_student_attendance_per_day",
            )
        ]

    def __str__(self) -> str:
        return f"{self.student.student_id} | {self.date} | {self.status}"


class AcademicRecord(models.Model):
    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="academic_records",
    )
    semester = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    subject_code = models.CharField(max_length=30)
    subject_name = models.CharField(max_length=150)
    marks_obtained = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0"))],
    )
    max_marks = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal("100.00"),
        validators=[MinValueValidator(Decimal("1"))],
    )
    grade = models.CharField(max_length=5, blank=True)
    remarks = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["semester", "subject_code"]
        constraints = [
            models.UniqueConstraint(
                fields=["student", "semester", "subject_code"],
                name="unique_student_semester_subject",
            )
        ]

    def clean(self) -> None:
        super().clean()
        if self.marks_obtained is not None and self.max_marks is not None:
            if self.marks_obtained > self.max_marks:
                raise ValidationError(
                    {"marks_obtained": "Marks obtained cannot exceed maximum marks."}
                )

    @property
    def percentage(self) -> float:
        if self.max_marks and self.max_marks > 0:
            return round(float((self.marks_obtained / self.max_marks) * 100), 1)
        return 0.0

    def compute_grade(self) -> str:
        pct = self.percentage
        if pct >= 90:
            return "A+"
        if pct >= 80:
            return "A"
        if pct >= 70:
            return "B+"
        if pct >= 60:
            return "B"
        if pct >= 50:
            return "C"
        if pct >= 40:
            return "D"
        return "F"

    def save(self, *args, **kwargs) -> None:
        if not self.grade:
            self.grade = self.compute_grade()
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.student.student_id} | Sem {self.semester} | {self.subject_code}"
