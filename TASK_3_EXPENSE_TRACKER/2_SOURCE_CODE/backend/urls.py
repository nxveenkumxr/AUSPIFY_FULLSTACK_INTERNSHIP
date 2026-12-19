"""Root URL configuration for Task 3 — Expense Tracker."""
from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("favicon.ico", RedirectView.as_view(url="/static/images/logo.svg", permanent=True)),
    path("django-admin/", admin.site.urls),
    path("", include("backend.tracker.urls")),
]
