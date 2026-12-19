# Task 6 — Learning Management System (LearnFlow LMS)

Role-based Learning Management System for **Administrators**, **Instructors**, and **Students**, built with HTML5, CSS3, JavaScript, Bootstrap 5, Python, Django, and MySQL.

## Demo Accounts (Local Development)

| Role | Username | Password |
| :--- | :--- | :--- |
| **Administrator** | `admin` | `Admin@2026!LMS` |
| **Instructor** | `instructor` | `Inst@2026!LMS` |
| **Student** | `student` | `Stud@2026!LMS` |

## Setup Commands (Windows PowerShell)

```powershell
cd d:\AUSPIFY_FULL_STACK_INTERNSHIP\TASK_6_LEARNING_MANAGEMENT_SYSTEM\2_SOURCE_CODE
& "C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe" -u root -p -e "source database/init_mysql.sql"
Copy-Item .env.example .env
notepad .env
python manage.py migrate
python manage.py seed_lms_data
python manage.py test backend.lms
python manage.py runserver 127.0.0.1:8004
```

## Screenshots Captured (`../1_SCREENSHOTS/`)

- [x] `01_home_light.png`
- [x] `02_home_dark.png`
- [x] `03_courses_catalog.png`
- [x] `04_course_detail.png`
- [x] `05_student_dashboard.png`
- [x] `06_instructor_dashboard.png`
- [x] `07_admin_dashboard.png`
- [x] `08_mobile_course.png`
- [x] `09_quiz_attempt.png`
- [x] `10_quiz_result.png`
- [x] `11_assignment_submission.png`
- [x] `12_instructor_manage_course.png`
- [x] `13_mysql_tables.png`
