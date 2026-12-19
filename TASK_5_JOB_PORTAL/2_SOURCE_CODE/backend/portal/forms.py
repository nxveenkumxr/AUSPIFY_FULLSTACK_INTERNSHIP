"""Bootstrap 5 forms for Task 5 — Job Portal Application."""
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Application, Job, UserProfile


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


class RegisterForm(BootstrapMixin, UserCreationForm):
    role = forms.ChoiceField(choices=[("seeker", "Job Seeker"), ("employer", "Employer")])
    first_name = forms.CharField(max_length=50, required=True)
    last_name = forms.CharField(max_length=50, required=False)
    email = forms.EmailField(required=True)
    company_name = forms.CharField(max_length=150, required=False, help_text="Required if registering as an Employer")

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "role", "company_name", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("role") == "employer" and not cleaned.get("company_name", "").strip():
            self.add_error("company_name", "Company name is required for employers.")
        return cleaned


class SeekerProfileForm(BootstrapMixin, forms.ModelForm):
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50, required=False)
    email = forms.EmailField()

    class Meta:
        model = UserProfile
        fields = ["phone", "location", "skills", "bio", "resume"]
        widgets = {"bio": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user")
        super().__init__(*args, **kwargs)
        self.fields["first_name"].initial = self.user.first_name
        self.fields["last_name"].initial = self.user.last_name
        self.fields["email"].initial = self.user.email
        self._bs()

    def save(self, commit=True):
        prof = super().save(commit=False)
        self.user.first_name = self.cleaned_data["first_name"]
        self.user.last_name = self.cleaned_data["last_name"]
        self.user.email = self.cleaned_data["email"]
        if commit:
            self.user.save()
            prof.save()
        return prof


class EmployerProfileForm(BootstrapMixin, forms.ModelForm):
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50, required=False)
    email = forms.EmailField()

    class Meta:
        model = UserProfile
        fields = ["company_name", "company_website", "phone", "location", "bio"]
        widgets = {"bio": forms.Textarea(attrs={"rows": 3})}

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user")
        super().__init__(*args, **kwargs)
        self.fields["first_name"].initial = self.user.first_name
        self.fields["last_name"].initial = self.user.last_name
        self.fields["email"].initial = self.user.email
        self._bs()

    def save(self, commit=True):
        prof = super().save(commit=False)
        self.user.first_name = self.cleaned_data["first_name"]
        self.user.last_name = self.cleaned_data["last_name"]
        self.user.email = self.cleaned_data["email"]
        if commit:
            self.user.save()
            prof.save()
        return prof


class JobForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            "title",
            "company_name",
            "location",
            "job_type",
            "experience_level",
            "salary_min",
            "salary_max",
            "application_deadline",
            "required_skills",
            "description",
        ]
        widgets = {
            "application_deadline": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 5}),
            "required_skills": forms.TextInput(attrs={"placeholder": "Python, Django, MySQL, Bootstrap"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class ApplicationForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Application
        fields = ["cover_letter", "resume"]
        widgets = {
            "cover_letter": forms.Textarea(attrs={"rows": 4, "placeholder": "Why are you a great fit for this role?"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()


class ApplicationStatusForm(BootstrapMixin, forms.ModelForm):
    class Meta:
        model = Application
        fields = ["status"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._bs()
