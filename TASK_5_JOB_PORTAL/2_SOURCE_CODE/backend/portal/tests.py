"""Automated tests for Task 5 — Job Portal Application."""
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Application, Job, UserProfile


class JobPortalTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.admin = User.objects.create_superuser("adm_t", "a@t.com", "Strong!123")
        UserProfile.objects.create(user=self.admin, role=UserProfile.Role.ADMIN)
        self.emp = User.objects.create_user("emp_t", "e@t.com", "Strong!123")
        UserProfile.objects.create(user=self.emp, role=UserProfile.Role.EMPLOYER, company_name="Acme")
        self.seeker = User.objects.create_user("seek_t", "s@t.com", "Strong!123")
        UserProfile.objects.create(user=self.seeker, role=UserProfile.Role.SEEKER)
        self.other = User.objects.create_user("oth_t", "o@t.com", "Strong!123")
        UserProfile.objects.create(user=self.other, role=UserProfile.Role.SEEKER)

    def test_employer_posts_job_admin_approves_seeker_applies(self):
        self.client.force_login(self.emp)
        self.client.post(
            reverse("employer_job_create"),
            {
                "title": "Backend Engineer",
                "company_name": "Acme",
                "location": "Chennai",
                "job_type": "Full-Time",
                "experience_level": "Entry Level",
                "salary_min": "400000",
                "salary_max": "600000",
                "application_deadline": (timezone.localdate() + timedelta(days=20)).isoformat(),
                "required_skills": "Python, Django",
                "description": "Great backend role",
            },
        )
        job = Job.objects.get(title="Backend Engineer")
        self.assertEqual(job.status, Job.Status.PENDING)
        # Seeker cannot see pending job on list
        self.client.force_login(self.seeker)
        self.assertNotContains(self.client.get(reverse("job_list")), "Backend Engineer")

        # Admin approves
        self.client.force_login(self.admin)
        self.client.post(reverse("admin_job_status", args=[job.pk]), {"status": Job.Status.APPROVED})
        job.refresh_from_db()
        self.assertEqual(job.status, Job.Status.APPROVED)

        # Seeker applies with resume PDF
        self.client.force_login(self.seeker)
        fake_pdf = SimpleUploadedFile("cv.pdf", b"%PDF-1.4 test", content_type="application/pdf")
        self.client.post(reverse("apply_job", args=[job.pk]), {"cover_letter": "Hire me!", "resume": fake_pdf})
        app = Application.objects.get(job=job, applicant=self.seeker)

        # Unauthorized other seeker cannot download resume
        self.client.force_login(self.other)
        resp = self.client.get(reverse("download_resume", args=[app.pk]))
        self.assertRedirects(resp, reverse("dashboard"), fetch_redirect_response=False)

        # Employer updates status
        self.client.force_login(self.emp)
        self.client.post(reverse("employer_update_application", args=[app.pk]), {"status": Application.Status.SHORTLISTED})
        app.refresh_from_db()
        self.assertEqual(app.status, Application.Status.SHORTLISTED)

    def test_seeker_cannot_access_employer_or_admin(self):
        self.client.force_login(self.seeker)
        self.assertRedirects(self.client.get(reverse("employer_dashboard")), reverse("dashboard"), fetch_redirect_response=False)
        self.assertRedirects(self.client.get(reverse("admin_dashboard")), reverse("dashboard"), fetch_redirect_response=False)
