"""Bootstrap 5 styled forms for Task 3 — Expense Tracker."""
from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Category, Transaction


class BootstrapFormMixin:
    def _apply_bootstrap(self) -> None:
        for field in self.fields.values():
            w = field.widget
            if isinstance(w, forms.Select):
                w.attrs["class"] = f"{w.attrs.get('class', '')} form-select".strip()
            elif isinstance(w, forms.CheckboxInput):
                w.attrs["class"] = f"{w.attrs.get('class', '')} form-check-input".strip()
            elif isinstance(w, forms.TextInput) and w.input_type == "color":
                w.attrs["class"] = "form-control form-control-color w-100"
            else:
                w.attrs["class"] = f"{w.attrs.get('class', '')} form-control".strip()


class UserLoginForm(BootstrapFormMixin, AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update({"placeholder": "Username", "autofocus": True})
        self.fields["password"].widget.attrs.update({"placeholder": "Password"})
        self._apply_bootstrap()


class UserRegisterForm(BootstrapFormMixin, UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={"placeholder": "you@example.com"}))
    first_name = forms.CharField(max_length=50, required=True, widget=forms.TextInput(attrs={"placeholder": "First name"}))
    last_name = forms.CharField(max_length=50, required=False, widget=forms.TextInput(attrs={"placeholder": "Last name"}))

    class Meta:
        model = User
        fields = ["username", "first_name", "last_name", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update({"placeholder": "Choose a username"})
        self.fields["password1"].widget.attrs.update({"placeholder": "Create a strong password"})
        self.fields["password2"].widget.attrs.update({"placeholder": "Confirm password"})
        self._apply_bootstrap()

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email


class CategoryForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "category_type", "color"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g., Groceries, Bonus"}),
            "color": forms.TextInput(attrs={"type": "color"}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        self._apply_bootstrap()

    def clean_name(self):
        return self.cleaned_data["name"].strip()

    def clean(self):
        cleaned = super().clean()
        name = cleaned.get("name")
        ctype = cleaned.get("category_type")
        if self.user and name and ctype:
            qs = Category.objects.filter(user=self.user, name__iexact=name, category_type=ctype)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                self.add_error("name", f"You already have a {ctype} category named '{name}'.")
        return cleaned


class TransactionForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Transaction
        fields = [
            "transaction_type",
            "amount",
            "category",
            "description",
            "transaction_date",
            "payment_method",
        ]
        widgets = {
            "amount": forms.NumberInput(attrs={"step": "0.01", "min": "0.01", "placeholder": "0.00"}),
            "description": forms.TextInput(attrs={"placeholder": "e.g., Monthly salary, Grocery shopping"}),
            "transaction_date": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop("user")
        self.fixed_type = kwargs.pop("fixed_type", None)
        super().__init__(*args, **kwargs)
        qs = Category.objects.filter(user=self.user)
        if self.fixed_type:
            self.fields["transaction_type"].initial = self.fixed_type
            qs = qs.filter(category_type=self.fixed_type)
        self.fields["category"].queryset = qs
        self._apply_bootstrap()

    def clean(self):
        cleaned = super().clean()
        t_type = cleaned.get("transaction_type")
        category = cleaned.get("category")
        if category and category.user_id != self.user.id:
            self.add_error("category", "Invalid category selected.")
        if category and t_type and category.category_type != t_type:
            self.add_error(
                "category",
                f"'{category.name}' is a {category.category_type} category. Please choose a {t_type} category.",
            )
        return cleaned
