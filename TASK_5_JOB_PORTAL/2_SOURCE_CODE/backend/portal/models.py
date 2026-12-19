"""Database models for Task 5 — Job Portal Application."""
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone


resume_validator = FileExtensionValidator(allowed_extensions=["pdf", "doc", "docx"])


class UserProfile(models.Model):
    class Role(models.TextChoices):
        SEEKER = "seeker", "Job Seeker"
        EMPLOYER = "employer", "Employer"
        ADMIN = "admin", "Administrator"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )
    role = models.CharField(max_length=15, choices=Role.choices, default=Role.SEEKER)
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=120, blank=True)
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=255, blank=True, help_text="Comma-separated skills")
    resume = models.FileField(
        upload_to="resumes/profiles/",
        blank=True,
        null=True,
        validators=[resume_validator],
    )
    # Employer-specific fields
    company_name = models.CharField(max_length=150, blank=True)
    company_website = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def is_seeker(self) -> bool:
        return self.role == self.Role.SEEKER

    @property
    def is_employer(self) -> bool:
        return self.role == self.Role.EMPLOYER

    @property
    def is_portal_admin(self) -> bool:
        return self.role == self.Role.ADMIN or self.user.is_staff

    def __str__(self):
        return f"{self.user.username} ({self.get_role_display()})"


class Job(models.Model):
    class JobType(models.TextChoices):
        FULL_TIME = "Full-Time", "Full-Time"
        PART_TIME = "Part-Time", "Part-Time"
        INTERNSHIP = "Internship", "Internship"
        CONTRACT = "Contract", "Contract"
        REMOTE = "Remote", "Remote"

    class ExperienceLevel(models.TextChoices):
        FRESHER = "Fresher", "Fresher"
        ENTRY = "Entry Level", "Entry Level"
        MID = "Mid Level", "Mid Level"
        SENIOR = "Senior Level", "Senior Level"

    class Status(models.TextChoices):
        PENDING = "Pending", "Pending Approval"
        APPROVED = "Approved", "Approved"
        REJECTED = "Rejected", "Rejected"
        CLOSED = "Closed", "Closed"

    employer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posted_jobs",
    )
    title = models.CharField(max_length=160)
    company_name = models.CharField(max_length=150)
    description = models.TextField()
    required_skills = models.CharField(max_length=255, help_text="Comma-separated skills")
    location = models.CharField(max_length=120)
    salary_min = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    salary_max = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    job_type = models.CharField(max_length=20, choices=JobType.choices, default=JobType.FULL_TIME)
    experience_level = models.CharField(max_length=20, choices=ExperienceLevel.choices, default=ExperienceLevel.ENTRY)
    application_deadline = models.DateField(default=timezone.localdate)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["status", "job_type"]),
            models.Index(fields=["location"]),
        ]

    def clean(self):
        super().clean()
        if self.salary_min and self.salary_max and self.salary_min > self.salary_max:
            raise ValidationError({"salary_max": "Maximum salary must be greater than or equal to minimum salary."})

    @property
    def skill_list(self) -> list[str]:
        return [s.strip() for s in self.required_skills.split(",") if s.strip()]

    @property
    def salary_display(self) -> str:
        if self.salary_min and self.salary_max:
            return f"₹{int(self.salary_min):,} – ₹{int(self.salary_max):,}"
        if self.salary_min:
            return f"From ₹{int(self.salary_min):,}"
        return "Negotiable"

    def __str__(self):
        return f"{self.title} at {self.company_name}"


class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = "Applied", "Applied"
        REVIEWING = "Under Review", "Under Review"
        SHORTLISTED = "Shortlisted", "Shortlisted"
        INTERVIEW = "Interview", "Interview Scheduled"
        HIRED = "Hired", "Hired"
        REJECTED = "Rejected", "Rejected"

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="job_applications",
    )
    cover_letter = models.TextField(blank=True)
    resume = models.FileField(
        upload_to="resumes/applications/",
        blank=True,
        null=True,
        validators=[resume_validator],
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-applied_at"]
        constraints = [
            models.UniqueConstraint(fields=["job", "applicant"], name="unique_job_applicant")
        ]

    def __str__(self):
        return f"{self.applicant.username} -> {self.job.title}"
