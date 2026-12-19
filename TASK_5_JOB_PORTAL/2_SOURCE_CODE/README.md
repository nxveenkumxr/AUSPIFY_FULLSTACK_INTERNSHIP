# Task 5 — Job Portal Application (CareerHub)

Role-based job portal connecting **Job Seekers**, **Employers**, and **Administrators** using HTML5, CSS3, JavaScript, Bootstrap 5, Python, Django, and MySQL.

## Demo Accounts (Local Development)

| Role | Username | Password |
| :--- | :--- | :--- |
| **Administrator** | `admin` | `Admin@2026!JOB` |
| **Employer** | `employer` | `Emp@2026!JOB` |
| **Job Seeker** | `seeker` | `Seek@2026!JOB` |

## Setup Commands (Windows PowerShell)

```powershell
cd d:\AUSPIFY_FULL_STACK_INTERNSHIP\TASK_5_JOB_PORTAL\2_SOURCE_CODE
& "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p -e "source database/init_mysql.sql"
Copy-Item .env.example .env
notepad .env
python manage.py migrate
python manage.py seed_portal_data
python manage.py test backend.portal
python manage.py runserver 127.0.0.1:8003
```

## Screenshots Captured (`../1_SCREENSHOTS/`)

- [x] `01_home_light.png`
- [x] `02_home_dark.png`
- [x] `03_job_listings.png`
- [x] `04_seeker_dashboard.png`
- [x] `05_employer_dashboard.png`
- [x] `06_admin_dashboard.png`
- [x] `07_mobile_jobs.png`
- [x] `08_job_detail_apply.png`
- [x] `09_seeker_profile_resume.png`
- [x] `10_employer_applicants.png`
- [x] `11_employer_post_job.png`
- [x] `12_mysql_tables.png`
