# Auspify Full Stack Development Internship

This repository contains all **six** projects developed for the **Auspify Full Stack Development Internship** (Tasks 1–6).

- **Author:** Naveen Kumar S
- **GitHub Profile:** https://github.com/nxveenkumxr
- **Education:** B.E. Computer Science and Engineering (Honours), M.I.E.T Engineering College, Trichy (2026)

## Technology Stack

- **Frontend:** HTML5, CSS3, JavaScript (ES6+), Bootstrap 5
- **Backend (Tasks 2–6):** Python 3.12+, Django
- **Database (Tasks 2–6):** MySQL 8.0 (via Django ORM and `mysqlclient`)
- **Tools:** VS Code / Antigravity, Git, GitHub

## Project Completion Status

| Task | Project | Folder | Database | Screenshots | Status |
| :--- | :--- | :--- | :--- | :---: | :--- |
| Task 1 | Personal Portfolio Website | [TASK_1_PERSONAL_PORTFOLIO](./TASK_1_PERSONAL_PORTFOLIO/2_SOURCE_CODE/README.md) | Static Site | 7 | Completed (Updated, QA & Perf Optimized) |
| Task 2 | Student Management System | [TASK_2_STUDENT_MANAGEMENT_SYSTEM](./TASK_2_STUDENT_MANAGEMENT_SYSTEM/2_SOURCE_CODE/README.md) | `auspify_student_mgmt` | 10 | Completed (MySQL verified) |
| Task 3 | Expense Tracker | [TASK_3_EXPENSE_TRACKER](./TASK_3_EXPENSE_TRACKER/2_SOURCE_CODE/README.md) | `auspify_expense_tracker` | 10 | Completed (MySQL verified) |
| Task 4 | E-Commerce Website | [TASK_4_ECOMMERCE_WEBSITE](./TASK_4_ECOMMERCE_WEBSITE/2_SOURCE_CODE/README.md) | `auspify_ecommerce` | 12 | Completed (MySQL verified) |
| Task 5 | Job Portal | [TASK_5_JOB_PORTAL](./TASK_5_JOB_PORTAL/2_SOURCE_CODE/README.md) | `auspify_job_portal` | 12 | Completed (MySQL verified) |
| Task 6 | Learning Management System | [TASK_6_LEARNING_MANAGEMENT_SYSTEM](./TASK_6_LEARNING_MANAGEMENT_SYSTEM/2_SOURCE_CODE/README.md) | `auspify_lms` | 13 | Completed (MySQL verified) |

**Total Screenshots Captured:** `64` (Desktop, Light/Dark themes, Mobile responsive views, major workflows, and live MySQL 8 table inspections).

> All projects include a **Light / Dark theme toggle** (`localStorage` persisted) and **custom SVG branding/favicons** (Tasks 2–6 verified with zero `/favicon.ico` 404s, zero Django warnings, and zero pending migrations).

## Project Descriptions

1. **TASK 1 – Personal Portfolio Website:** Updated static developer portfolio ([`Naveenkumar_portfolio`](https://github.com/nxveenkumxr/Naveenkumar_portfolio)) showcasing profile, skills, VDart Academy & Auspify internships, Tasks 2–5 with real screenshots, and CivicConnect Web + Android APK showcase. Optimized with WebP `srcset`, inline SVG icons, GPU-composited scroll progress, and lean zero-dependency vanilla JS (`47 KB` initial cold transfer, `10 ms` TBT under `4×` CPU throttle).
2. **TASK 2 – Student Management System (`EduTrack SMS`):** Admin dashboard for managing student records (CRUD), profile photos, search & filters (department, year), attendance logs, and academic marks with auto-grade calculation.
3. **TASK 3 – Expense Tracker (`FinTrack`):** Personal finance tracker with user registration/login, strict per-user data isolation, income/expense CRUD, categories, printable monthly reports, filters, and pure JavaScript HTML5 Canvas charts.
4. **TASK 4 – E-Commerce Website (`ShopNest`):** Online shopping platform with product catalog, search/filtering/sorting, persistent MySQL shopping cart, atomic Cash on Delivery (COD) checkout, order history, and admin inventory/order management.
5. **TASK 5 – Job Portal (`CareerHub`):** Role-based platform for Job Seekers, Employers, and Administrators with PDF/DOC/DOCX resume uploads, authorized downloads, job posting/approval workflows, search/filters, and application status tracking.
6. **TASK 6 – Learning Management System (`LearnFlow LMS`):** Role-based learning platform for Administrators, Instructors, and Students with courses, lessons, downloadable materials, assignments & evaluation, auto-graded MCQ quizzes, and student progress tracking.

## Folder Structure

```text
AUSPIFY_FULL_STACK_INTERNSHIP/
├── TASK_1_PERSONAL_PORTFOLIO/
│   ├── 1_SCREENSHOTS/          # 7 portfolio screenshots
│   └── 2_SOURCE_CODE/          # Static HTML/CSS/JS portfolio + assets + resume PDF
├── TASK_2_STUDENT_MANAGEMENT_SYSTEM/
├── TASK_3_EXPENSE_TRACKER/
├── TASK_4_ECOMMERCE_WEBSITE/
├── TASK_5_JOB_PORTAL/
├── TASK_6_LEARNING_MANAGEMENT_SYSTEM/
│   ├── 1_SCREENSHOTS/          # Feature, theme, mobile & MySQL table screenshots
│   └── 2_SOURCE_CODE/
│       ├── frontend/           # HTML templates, CSS, JS, custom SVG logo
│       ├── backend/            # Django project settings and Django applications
│       ├── database/           # MySQL setup SQL script and schema reference
│       ├── .env.example        # Environment variable template (never commit .env)
│       ├── requirements.txt    # Python dependencies
│       ├── manage.py           # Django management command entry point
│       └── README.md           # Task-specific setup and testing guide
└── INTERNSHIP_README.md
```

## GitHub Repository Information

- **Author:** Naveen Kumar S
- **Portfolio Repository (Task 1):** https://github.com/nxveenkumxr/Naveenkumar_portfolio
- **Main Internship Repository URL:** https://github.com/nxveenkumxr/AUSPIFY_FULLSTACK_INTERNSHIP
- **Branch:** `main`

## Supporting Files & Reports

- [SUBMISSION_REPORT.md](./SUBMISSION_REPORT.md) — Complete internship submission summary, demo accounts, and run instructions
- [QA_AND_PERFORMANCE_REPORT.md](./QA_AND_PERFORMANCE_REPORT.md) — Full testing, accessibility, and performance verification report
- Per-task `README.md`, `requirements.txt`, `.env.example`, `database/init_mysql.sql`, and `database/schema_reference.md`

## Submission Checklist

- [x] All 6 completed tasks (`TASK_1` through `TASK_6`)
- [x] Source code verified (zero Django warnings, zero pending migrations, 19/19 MySQL tests passing)
- [x] Supporting files and documentation (`README.md`, `INTERNSHIP_README.md`, `SUBMISSION_REPORT.md`, `QA_AND_PERFORMANCE_REPORT.md`, SQL scripts, ERDs, `.env.example`, `requirements.txt`)
- [x] Screenshots / reports (`64` screenshots saved across `TASK_1`–`TASK_6` `1_SCREENSHOTS/`)
- [x] All projects in one ZIP file (`AUSPIFY_FULLSTACK_INTERNSHIP_SUBMISSION.zip`, secrets excluded)
- [x] GitHub repository link: https://github.com/nxveenkumxr/AUSPIFY_FULLSTACK_INTERNSHIP
- [ ] ZIP file successfully uploaded (manual upload required in your submission portal)
