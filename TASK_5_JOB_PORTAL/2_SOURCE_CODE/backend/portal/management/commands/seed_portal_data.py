"""Idempotent seeder for Task 5 — Job Portal Application."""
from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from backend.portal.models import Application, Job, UserProfile


class Command(BaseCommand):
    help = "Seeds Admin, Employer, Job Seeker accounts, jobs, and sample application."

    def handle(self, *args, **options):
        User = get_user_model()
        admin, _ = User.objects.get_or_create(username="admin", defaults={"email": "admin@careerhub.edu", "is_staff": True, "is_superuser": True, "first_name": "Portal", "last_name": "Admin"})
        admin.set_password("Admin@2026!JOB")
        admin.is_staff = True
        admin.is_superuser = True
        admin.save()
        UserProfile.objects.update_or_create(user=admin, defaults={"role": UserProfile.Role.ADMIN})

        employer, _ = User.objects.get_or_create(username="employer", defaults={"email": "hr@technova.edu", "first_name": "Karthik", "last_name": "HR"})
        employer.set_password("Emp@2026!JOB")
        employer.save()
        UserProfile.objects.update_or_create(
            user=employer,
            defaults={"role": UserProfile.Role.EMPLOYER, "company_name": "TechNova Solutions", "location": "Chennai", "phone": "+91 98400 11223", "company_website": "https://example.com"},
        )

        seeker, _ = User.objects.get_or_create(username="seeker", defaults={"email": "seeker@careerhub.edu", "first_name": "Sneha", "last_name": "Priya"})
        seeker.set_password("Seek@2026!JOB")
        seeker.save()
        UserProfile.objects.update_or_create(
            user=seeker,
            defaults={"role": UserProfile.Role.SEEKER, "location": "Bengaluru", "skills": "Python, Django, MySQL, Bootstrap", "bio": "Computer science graduate passionate about backend web development."},
        )

        dl = timezone.localdate() + timedelta(days=30)
        jobs_data = [
            ("Junior Python Django Developer", "TechNova Solutions", "Chennai", "Full-Time", "Entry Level", Decimal("350000"), Decimal("550000"), "Python, Django, MySQL, HTML, CSS", Job.Status.APPROVED, "Build and maintain scalable Django web applications and REST-free server-rendered portals."),
            ("Full Stack Intern", "TechNova Solutions", "Remote", "Internship", "Fresher", Decimal("180000"), Decimal("240000"), "HTML5, CSS3, Bootstrap 5, JavaScript, Python", Job.Status.APPROVED, "6-month paid internship working directly with senior mentors on client projects."),
            ("Frontend Bootstrap Developer", "TechNova Solutions", "Bengaluru", "Full-Time", "Mid Level", Decimal("600000"), Decimal("850000"), "HTML5, CSS3, Bootstrap, JavaScript, Responsive Design", Job.Status.APPROVED, "Craft responsive dashboards and accessible user interfaces."),
            ("Database Administrator (MySQL)", "TechNova Solutions", "Hyderabad", "Contract", "Senior Level", Decimal("900000"), Decimal("1300000"), "MySQL, Indexing, Backup, SQL Optimization", Job.Status.PENDING, "Pending admin review: optimize MySQL schemas, queries, and backup pipelines."),
        ]
        first_job = None
        for title, company, loc, jtype, exp, smin, smax, skills, status, desc in jobs_data:
            j, _ = Job.objects.get_or_create(
                title=title,
                employer=employer,
                defaults={
                    "company_name": company,
                    "location": loc,
                    "job_type": jtype,
                    "experience_level": exp,
                    "salary_min": smin,
                    "salary_max": smax,
                    "required_skills": skills,
                    "application_deadline": dl,
                    "status": status,
                    "description": desc,
                },
            )
            if first_job is None:
                first_job = j

        if first_job:
            Application.objects.get_or_create(
                job=first_job,
                applicant=seeker,
                defaults={"cover_letter": "Excited to contribute my Django and MySQL skills to TechNova Solutions.", "status": Application.Status.SHORTLISTED},
            )

        self.stdout.write(self.style.SUCCESS(f"Portal ready: {Job.objects.count()} jobs, {Application.objects.count()} applications."))
