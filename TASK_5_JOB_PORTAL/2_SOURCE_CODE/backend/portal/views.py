"""Views for Task 5 — Job Portal Application with strict RBAC."""
import mimetypes
from functools import wraps

from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import (
    ApplicationForm,
    ApplicationStatusForm,
    EmployerProfileForm,
    JobForm,
    LoginForm,
    RegisterForm,
    SeekerProfileForm,
)
from .models import Application, Job, UserProfile


def _get_role(user):
    if user.is_staff:
        return "admin"
    prof, _ = UserProfile.objects.get_or_create(user=user)
    return prof.role


def role_required(*allowed_roles):
    def decorator(view_func):
        @login_required(login_url="login")
        @wraps(view_func)
        def _wrapped(request, *args, **kwargs):
            role = _get_role(request.user)
            if role not in allowed_roles:
                messages.error(request, "You do not have permission to access that page.")
                return redirect("dashboard")
            return view_func(request, *args, **kwargs)

        return _wrapped

    return decorator


# ---------- Public Views ----------
def home(request):
    latest_jobs = Job.objects.filter(status=Job.Status.APPROVED)[:6]
    stats = {
        "jobs": Job.objects.filter(status=Job.Status.APPROVED).count(),
        "employers": UserProfile.objects.filter(role=UserProfile.Role.EMPLOYER).count(),
        "seekers": UserProfile.objects.filter(role=UserProfile.Role.SEEKER).count(),
    }
    return render(request, "portal/home.html", {"latest_jobs": latest_jobs, "stats": stats})


def job_list(request):
    qs = Job.objects.filter(status=Job.Status.APPROVED)
    q = request.GET.get("q", "").strip()
    location = request.GET.get("location", "").strip()
    job_type = request.GET.get("job_type", "").strip()
    min_salary = request.GET.get("min_salary", "").strip()

    if q:
        qs = qs.filter(
            Q(title__icontains=q)
            | Q(company_name__icontains=q)
            | Q(required_skills__icontains=q)
            | Q(description__icontains=q)
        )
    if location:
        qs = qs.filter(location__icontains=location)
    if job_type:
        qs = qs.filter(job_type=job_type)
    if min_salary.isdigit():
        qs = qs.filter(salary_max__gte=int(min_salary))

    paginator = Paginator(qs, 9)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(
        request,
        "portal/job_list.html",
        {
            "page_obj": page_obj,
            "result_count": qs.count(),
            "job_types": Job.JobType.choices,
            "filters": {"q": q, "location": location, "job_type": job_type, "min_salary": min_salary},
        },
    )


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    can_view = job.status == Job.Status.APPROVED
    if request.user.is_authenticated:
        if request.user.is_staff or job.employer_id == request.user.id:
            can_view = True
    if not can_view:
        raise Http404("Job posting not available.")

    already_applied = False
    if request.user.is_authenticated:
        already_applied = Application.objects.filter(job=job, applicant=request.user).exists()

    form = ApplicationForm()
    return render(
        request,
        "portal/job_detail.html",
        {"job": job, "already_applied": already_applied, "form": form},
    )


# ---------- Auth & Role Redirect ----------
def user_register(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        UserProfile.objects.create(
            user=user,
            role=form.cleaned_data["role"],
            company_name=form.cleaned_data.get("company_name", ""),
        )
        login(request, user)
        messages.success(request, "Account created successfully!")
        return redirect("dashboard")
    return render(request, "auth/register.html", {"form": form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = LoginForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get("next") or "dashboard")
    if request.method == "POST":
        messages.error(request, "Invalid username or password.")
    return render(request, "auth/login.html", {"form": form})


@require_POST
@login_required
def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect("home")


@login_required
def dashboard(request):
    role = _get_role(request.user)
    if role == "admin":
        return redirect("admin_dashboard")
    if role == "employer":
        return redirect("employer_dashboard")
    return redirect("seeker_dashboard")


# ---------- Job Seeker ----------
@role_required("seeker")
def seeker_dashboard(request):
    apps = Application.objects.filter(applicant=request.user).select_related("job")
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    return render(
        request,
        "seeker/dashboard.html",
        {
            "applications": apps[:10],
            "total_applied": apps.count(),
            "shortlisted": apps.filter(status__in=[Application.Status.SHORTLISTED, Application.Status.INTERVIEW, Application.Status.HIRED]).count(),
            "profile": profile,
        },
    )


@role_required("seeker")
def seeker_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    form = SeekerProfileForm(request.POST or None, request.FILES or None, instance=profile, user=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Profile & resume updated.")
        return redirect("seeker_profile")
    return render(request, "seeker/profile.html", {"form": form, "profile": profile})


@role_required("seeker")
@require_POST
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk, status=Job.Status.APPROVED)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, "You have already applied for this job.")
        return redirect("job_detail", pk=job.pk)
    form = ApplicationForm(request.POST, request.FILES)
    if form.is_valid():
        app = form.save(commit=False)
        app.job = job
        app.applicant = request.user
        # Fallback to profile resume if not uploaded specifically for this application
        if not app.resume and hasattr(request.user, "profile") and request.user.profile.resume:
            app.resume = request.user.profile.resume
        app.save()
        messages.success(request, f"Application submitted for '{job.title}'!")
        return redirect("seeker_applications")
    messages.error(request, "Please upload a valid PDF, DOC, or DOCX resume.")
    return redirect("job_detail", pk=job.pk)


@role_required("seeker")
def seeker_applications(request):
    applications = Application.objects.filter(applicant=request.user).select_related("job")
    return render(request, "seeker/applications.html", {"applications": applications})


# ---------- Employer ----------
@role_required("employer")
def employer_dashboard(request):
    jobs = Job.objects.filter(employer=request.user).annotate(app_count=Count("applications"))
    total_apps = Application.objects.filter(job__employer=request.user).count()
    return render(
        request,
        "employer/dashboard.html",
        {
            "jobs": jobs,
            "total_jobs": jobs.count(),
            "approved_jobs": jobs.filter(status=Job.Status.APPROVED).count(),
            "pending_jobs": jobs.filter(status=Job.Status.PENDING).count(),
            "total_apps": total_apps,
        },
    )


@role_required("employer")
def employer_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    form = EmployerProfileForm(request.POST or None, instance=profile, user=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Employer profile updated.")
        return redirect("employer_profile")
    return render(request, "employer/profile.html", {"form": form})


@role_required("employer")
def employer_job_create(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    initial = {"company_name": profile.company_name, "location": profile.location}
    form = JobForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        job = form.save(commit=False)
        job.employer = request.user
        job.status = Job.Status.PENDING
        job.save()
        messages.success(request, "Job posted! It will appear publicly once approved by Admin.")
        return redirect("employer_dashboard")
    return render(request, "employer/job_form.html", {"form": form, "page_title": "Post New Job"})


@role_required("employer")
def employer_job_edit(request, pk):
    job = get_object_or_404(Job, pk=pk, employer=request.user)
    form = JobForm(request.POST or None, instance=job)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Job posting updated.")
        return redirect("employer_dashboard")
    return render(request, "employer/job_form.html", {"form": form, "job": job, "page_title": "Edit Job Posting"})


@role_required("employer")
@require_POST
def employer_job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk, employer=request.user)
    job.delete()
    messages.success(request, "Job posting deleted.")
    return redirect("employer_dashboard")


@role_required("employer")
def employer_job_applicants(request, pk):
    job = get_object_or_404(Job, pk=pk, employer=request.user)
    applications = Application.objects.filter(job=job).select_related("applicant", "applicant__profile")
    return render(
        request,
        "employer/applicants.html",
        {"job": job, "applications": applications, "status_choices": Application.Status.choices},
    )


@role_required("employer")
@require_POST
def employer_update_application(request, app_id):
    app = get_object_or_404(Application, pk=app_id, job__employer=request.user)
    form = ApplicationStatusForm(request.POST, instance=app)
    if form.is_valid():
        form.save()
        messages.success(request, f"Updated status for {app.applicant.username} to {app.status}.")
    return redirect("employer_job_applicants", pk=app.job_id)


# ---------- Secure Resume Download ----------
@login_required
def download_resume(request, app_id):
    app = get_object_or_404(Application.objects.select_related("job"), pk=app_id)
    is_authorized = (
        request.user.is_staff
        or app.applicant_id == request.user.id
        or app.job.employer_id == request.user.id
    )
    if not is_authorized:
        messages.error(request, "Not authorized to download this resume.")
        return redirect("dashboard")
    if not app.resume:
        raise Http404("No resume file attached.")
    content_type, _ = mimetypes.guess_type(app.resume.name)
    return FileResponse(app.resume.open("rb"), as_attachment=True, content_type=content_type or "application/octet-stream")


# ---------- Administrator ----------
@role_required("admin")
def admin_dashboard(request):
    return render(
        request,
        "admin_panel/dashboard.html",
        {
            "total_users": User.objects.filter(is_staff=False).count(),
            "total_seekers": UserProfile.objects.filter(role=UserProfile.Role.SEEKER).count(),
            "total_employers": UserProfile.objects.filter(role=UserProfile.Role.EMPLOYER).count(),
            "total_jobs": Job.objects.count(),
            "pending_jobs": Job.objects.filter(status=Job.Status.PENDING).count(),
            "total_apps": Application.objects.count(),
            "pending_list": Job.objects.filter(status=Job.Status.PENDING)[:6],
        },
    )


@role_required("admin")
def admin_jobs(request):
    jobs = Job.objects.select_related("employer").annotate(app_count=Count("applications"))
    return render(request, "admin_panel/jobs.html", {"jobs": jobs})


@role_required("admin")
@require_POST
def admin_job_status(request, pk):
    job = get_object_or_404(Job, pk=pk)
    new_status = request.POST.get("status", "")
    if new_status in {Job.Status.APPROVED, Job.Status.REJECTED, Job.Status.CLOSED}:
        job.status = new_status
        job.save(update_fields=["status"])
        messages.success(request, f"Job '{job.title}' marked as {new_status}.")
    return redirect("admin_jobs")


@role_required("admin")
def admin_users(request):
    profiles = UserProfile.objects.select_related("user").all().order_by("-created_at")
    return render(request, "admin_panel/users.html", {"profiles": profiles})


@role_required("admin")
def admin_applications(request):
    applications = Application.objects.select_related("job", "applicant").all()
    return render(request, "admin_panel/applications.html", {"applications": applications})
