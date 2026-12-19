from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("jobs/", views.job_list, name="job_list"),
    path("jobs/<int:pk>/", views.job_detail, name="job_detail"),
    path("jobs/<int:pk>/apply/", views.apply_job, name="apply_job"),
    path("register/", views.user_register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    # Job Seeker
    path("seeker/", views.seeker_dashboard, name="seeker_dashboard"),
    path("seeker/profile/", views.seeker_profile, name="seeker_profile"),
    path("seeker/applications/", views.seeker_applications, name="seeker_applications"),
    # Employer
    path("employer/", views.employer_dashboard, name="employer_dashboard"),
    path("employer/profile/", views.employer_profile, name="employer_profile"),
    path("employer/jobs/new/", views.employer_job_create, name="employer_job_create"),
    path("employer/jobs/<int:pk>/edit/", views.employer_job_edit, name="employer_job_edit"),
    path("employer/jobs/<int:pk>/delete/", views.employer_job_delete, name="employer_job_delete"),
    path("employer/jobs/<int:pk>/applicants/", views.employer_job_applicants, name="employer_job_applicants"),
    path("employer/applications/<int:app_id>/status/", views.employer_update_application, name="employer_update_application"),
    # Secure resume download
    path("applications/<int:app_id>/resume/", views.download_resume, name="download_resume"),
    # Portal Admin
    path("portal-admin/", views.admin_dashboard, name="admin_dashboard"),
    path("portal-admin/jobs/", views.admin_jobs, name="admin_jobs"),
    path("portal-admin/jobs/<int:pk>/status/", views.admin_job_status, name="admin_job_status"),
    path("portal-admin/users/", views.admin_users, name="admin_users"),
    path("portal-admin/applications/", views.admin_applications, name="admin_applications"),
]
