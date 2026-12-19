"""Django forms with Bootstrap 5 styling for Student Management System."""
from django import forms
from django.contrib.auth.forms import AuthenticationForm

from .models import AcademicRecord, Attendance, Department, Student


class BootstrapFormMixin:
    """Applies Bootstrap 5 classes to form widgets cleanly."""

    def _apply_bootstrap_classes(self) -> None:
        for field in self.fields.values():
            widget = field.widget
            if isinstance(widget, forms.Select):
                existing = widget.attrs.get("class", "")
                widget.attrs["class"] = f"{existing} form-select".strip()
            elif isinstance(widget, forms.CheckboxInput):
                existing = widget.attrs.get("class", "")
                widget.attrs["class"] = f"{existing} form-check-input".strip()
            else:
                existing = widget.attrs.get("class", "")
                widget.attrs["class"] = f"{existing} form-control".strip()


class AdminLoginForm(BootstrapFormMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update({"placeholder": "Enter admin username", "autofocus": True})
        self.fields["password"].widget.attrs.update({"placeholder": "Enter password"})
        self._apply_bootstrap_classes()


class DepartmentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Department
        fields = ["code", "name", "description"]
        widgets = {
            "code": forms.TextInput(attrs={"placeholder": "e.g., CSE"}),
            "name": forms.TextInput(attrs={"placeholder": "e.g., Computer Science & Engineering"}),
            "description": forms.Textarea(attrs={"rows": 2, "placeholder": "Optional short description"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._apply_bootstrap_classes()

    def clean_code(self):
        return self.cleaned_data["code"].strip().upper()


class StudentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "student_id",
            "full_name",
            "email",
            "phone_number",
            "gender",
            "date_of_birth",
            "department",
            "year_of_study",
            "admission_date",
            "address",
            "profile_image",
        ]
        widgets = {
            "student_id": forms.TextInput(attrs={"placeholder": "STU-2026-001"}),
            "full_name": forms.TextInput(attrs={"placeholder": "Full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "student@example.edu"}),
            "phone_number": forms.TextInput(attrs={"placeholder": "+91 98765 43210"}),
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "admission_date": forms.DateInput(attrs={"type": "date"}),
            "address": forms.Textarea(attrs={"rows": 3, "placeholder": "Full residential address"}),
            "profile_image": forms.ClearableFileInput(attrs={"accept": "image/*"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._apply_bootstrap_classes()

    def clean_student_id(self):
        return self.cleaned_data["student_id"].strip().upper()

    def clean_profile_image(self):
        image = self.cleaned_data.get("profile_image")
        if image and hasattr(image, "size"):
            max_bytes = 2 * 1024 * 1024  # 2 MB
            if image.size > max_bytes:
                raise forms.ValidationError("Profile image must be 2 MB or smaller.")
        return image


class AttendanceForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ["date", "status", "remarks"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "remarks": forms.TextInput(attrs={"placeholder": "Optional note (e.g., medical leave)"}),
        }

    def __init__(self, *args, **kwargs):
        self.student = kwargs.pop("student", None)
        super().__init__(*args, **kwargs)
        self._apply_bootstrap_classes()

    def clean(self):
        cleaned = super().clean()
        date = cleaned.get("date")
        if self.student and date:
            qs = Attendance.objects.filter(student=self.student, date=date)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                self.add_error("date", "Attendance for this student on this date already exists.")
        return cleaned


class AcademicRecordForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = AcademicRecord
        fields = [
            "semester",
            "subject_code",
            "subject_name",
            "marks_obtained",
            "max_marks",
            "grade",
            "remarks",
        ]
        widgets = {
            "semester": forms.NumberInput(attrs={"min": 1, "max": 12, "placeholder": "1"}),
            "subject_code": forms.TextInput(attrs={"placeholder": "e.g., CS101"}),
            "subject_name": forms.TextInput(attrs={"placeholder": "e.g., Data Structures"}),
            "marks_obtained": forms.NumberInput(attrs={"step": "0.01", "min": 0}),
            "max_marks": forms.NumberInput(attrs={"step": "0.01", "min": 1}),
            "grade": forms.TextInput(attrs={"placeholder": "Auto if blank"}),
            "remarks": forms.TextInput(attrs={"placeholder": "Optional remarks"}),
        }

    def __init__(self, *args, **kwargs):
        self.student = kwargs.pop("student", None)
        super().__init__(*args, **kwargs)
        self.fields["grade"].required = False
        self._apply_bootstrap_classes()

    def clean_subject_code(self):
        return self.cleaned_data["subject_code"].strip().upper()

    def clean(self):
        cleaned = super().clean()
        semester = cleaned.get("semester")
        subject_code = cleaned.get("subject_code")
        if self.student and semester and subject_code:
            qs = AcademicRecord.objects.filter(
                student=self.student,
                semester=semester,
                subject_code=subject_code,
            )
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                self.add_error(
                    "subject_code",
                    "This subject is already recorded for the selected semester.",
                )
        return cleaned
