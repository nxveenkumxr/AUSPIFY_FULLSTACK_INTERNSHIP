# Task 2 — Student Management System

A full-stack **Student Management System** built with HTML5, CSS3, JavaScript, Bootstrap 5, Python, Django, and MySQL for the **Auspify Full Stack Development Internship**.

## Features

- **Admin Authentication:** Secure login/logout backed by Django authentication and password hashing (staff/superuser access only).
- **Admin Dashboard:** Total students, department count, attendance/academic totals, department-wise and year-wise student counts with progress bars, and recent student registrations.
- **Student CRUD:** Add, view, edit, and delete student records with confirmation page.
- **Student Profile Page:** Profile photo with fallback initials avatar, personal details, admission details, attendance summary/logs, and academic records/marks with automatic grade calculation.
- **Search & Filters:** Search by Student ID, name, email, or phone number, and filter by department and year of study (with pagination).
- **Department Management:** Create and view departments with student counts; protected delete prevents deleting departments that still have assigned students.
- **Data Integrity:** Unique Student ID, email, department code/name, `(student, date)` attendance constraint, and `(student, semester, subject_code)` academic constraint.
- **Responsive Design:** Bootstrap 5 layout with collapsible mobile sidebar and live image upload preview.

## Technologies Used

- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap 5, Bootstrap Icons
- **Backend:** Python 3.12+, Django
- **Database:** MySQL 8.0 (via `mysqlclient` and Django ORM)
- **Image Processing:** Pillow

## Folder Structure

```text
TASK_2_STUDENT_MANAGEMENT_SYSTEM/
├── 1_SCREENSHOTS/              # Store screenshots here (no source code)
└── 2_SOURCE_CODE/
    ├── backend/
    │   ├── settings.py         # Django & MySQL config (reads .env)
    │   ├── urls.py
    │   ├── wsgi.py / asgi.py
    │   └── students/           # Main Django app (models, forms, views, urls, tests)
    │       └── management/commands/seed_sample_data.py
    ├── database/
    │   ├── init_mysql.sql      # MySQL database creation script
    │   └── schema_reference.md # ERD and constraints
    ├── frontend/
    │   ├── static/css/style.css
    │   ├── static/js/main.js
    │   └── templates/          # Bootstrap 5 HTML templates
    ├── .env.example            # Copy to .env with your local MySQL credentials
    ├── manage.py
    ├── requirements.txt
    └── README.md
```

## Setup Instructions (Windows PowerShell)

### 1. Open the project folder

```powershell
cd d:\AUSPIFY_FULL_STACK_INTERNSHIP\TASK_2_STUDENT_MANAGEMENT_SYSTEM\2_SOURCE_CODE
```

### 2. Optional: Create & activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

*(Skip creating `.venv` if you prefer using your globally installed Django/mysqlclient/Pillow packages.)*

### 3. Create the MySQL database

Open MySQL Workbench or run in PowerShell (replace `root` if you use another user):

```powershell
& "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p -e "source database/init_mysql.sql"
```

### 4. Configure `.env`

Copy `.env.example` to `.env` and fill in your real MySQL password and a secret key:

```powershell
Copy-Item .env.example .env
notepad .env
```

### 5. Run Django migrations

```powershell
python manage.py migrate
```

### 6. Create an Admin (superuser) account

```powershell
python manage.py createsuperuser
```

### 7. Optional: Load sample departments, students, attendance & marks

```powershell
python manage.py seed_sample_data
```

### 8. Run the development server

```powershell
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` and sign in with the superuser credentials you created in step 6.

## Testing

After configuring `.env` with MySQL credentials:

```powershell
python manage.py check
python manage.py test backend.students
```

Manual testing checklist:
1. Unauthenticated visit to `/` redirects to `/login/`.
2. Sign in with your admin account and confirm dashboard KPIs, department breakdown, year breakdown, and recent registrations.
3. Add a department, then add a student with a profile photo.
4. Confirm search, department filter, and year filter on `/students/`.
5. Open the student profile, add attendance and academic records, and confirm percentages & grades auto-update.
6. Try adding duplicate attendance for the same date and verify the validation error appears.
7. Edit the student and confirm changes persist in MySQL.
8. Delete a test student and confirm linked attendance/academic rows are removed.
9. Resize the browser to mobile width and verify the sidebar collapses cleanly.
10. Sign out and verify protected pages require login again.

## Screenshots Captured (`../1_SCREENSHOTS/`)

- [x] `01_login_page.png`
- [x] `02_admin_dashboard_light.png`
- [x] `03_admin_dashboard_dark.png`
- [x] `04_students_list.png`
- [x] `05_student_profile.png`
- [x] `06_departments.png`
- [x] `07_mobile_dashboard.png`
- [x] `08_add_student_form.png`
- [x] `09_delete_confirmation.png`
- [x] `10_mysql_tables.png`
