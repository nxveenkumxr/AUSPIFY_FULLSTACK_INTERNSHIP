"""Bootstrap 5 forms for Task 6 — Learning Management System."""
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Assignment, Course, Lesson, Question, Quiz, Submission


class BootstrapMixin:
    def _bs(self):
        for f in self.fields.values():
            w = f.widget
            if isinstance(w, forms.Select):
                w.attrs["class"] = f"{w.attrs.get('class', '')} form-select".strip()
            else:
                w.attrs["class"] = f"{w.attrs.get('class', '')} form-control".strip()


class LoginForm(BootstrapMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class StudentRegisterForm(BootstrapMixin, UserCreationForm):
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50, required=False)
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Email is already registered.")
        return email


class CourseForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "category", "duration", "level", "status", "description", "image"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class LessonForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ["title", "order", "content", "material"]
        widgets = {"content": forms.Textarea(attrs={"rows": 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class AssignmentForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ["title", "description", "deadline", "max_marks"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "deadline": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class SubmissionForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Submission
        fields = ["file", "notes"]
        widgets = {"notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Optional notes for your instructor"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class EvaluateSubmissionForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Submission
        fields = ["marks", "feedback"]
        widgets = {"feedback": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class QuizForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ["title", "description"]
        widgets = {"description": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class QuestionForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Question
        fields = ["text", "option_a", "option_b", "option_c", "option_d", "correct_option"]
        widgets = {"text": forms.Textarea(attrs={"rows": 2})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()
