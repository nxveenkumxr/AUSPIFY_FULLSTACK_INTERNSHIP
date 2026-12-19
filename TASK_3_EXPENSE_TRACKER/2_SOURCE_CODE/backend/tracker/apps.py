from django.apps import AppConfig


class TrackerConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "backend.tracker"
    verbose_name = "Expense Tracker"
