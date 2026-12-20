# Auspify Full Stack Development Internship — Final Submission Report

- **Intern Name:** Naveen Kumar S
- **Education:** B.E. Computer Science and Engineering (Honours), M.I.E.T Engineering College, Trichy (2026, CGPA 8.16)
- **Location:** Pudukkottai, Tamil Nadu (Currently living in Taramani, Chennai)
- **GitHub Profile:** https://github.com/nxveenkumxr
- **Internship Repository:** https://github.com/nxveenkumxr/AUSPIFY_FULLSTACK_INTERNSHIP
- **Portfolio Repository (Task 1):** https://github.com/nxveenkumxr/Naveenkumar_portfolio
- **LinkedIn:** https://www.linkedin.com/in/naveen-kumar-s-785nks
- **Email:** `naveenkumarsri785@gmail.com`

---

## 1. Completed Tasks Overview (Tasks 1–6)

| Task | Project Name | Folder | Stack | MySQL Database | Tests | Screenshots |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Task 1** | Personal Portfolio Website | `TASK_1_PERSONAL_PORTFOLIO` | HTML5, CSS3, JS (Vanilla), Bootstrap 5 | Static Site | QA Audited (28/31 auto checks; 3 external notes) | 7 |
| **Task 2** | Student Management System (`EduTrack SMS`) | `TASK_2_STUDENT_MANAGEMENT_SYSTEM` | HTML5, CSS3, JS, Bootstrap 5, Python, Django, MySQL | `auspify_student_mgmt` | 7/7 PASS (MySQL) | 10 |
| **Task 3** | Expense Tracker (`FinTrack`) | `TASK_3_EXPENSE_TRACKER` | HTML5, CSS3, JS (Canvas Charts), Bootstrap 5, Python, Django, MySQL | `auspify_expense_tracker` | 5/5 PASS (MySQL) | 10 |
| **Task 4** | E-Commerce Website (`ShopNest`) | `TASK_4_ECOMMERCE_WEBSITE` | HTML5, CSS3, JS, Bootstrap 5, Python, Django, MySQL | `auspify_ecommerce` | 4/4 PASS (MySQL) | 12 |
| **Task 5** | Job Portal (`CareerHub`) | `TASK_5_JOB_PORTAL` | HTML5, CSS3, JS, Bootstrap 5, Python, Django, MySQL | `auspify_job_portal` | 2/2 PASS (MySQL) | 12 |
| **Task 6** | Learning Management System (`LearnFlow LMS`) | `TASK_6_LEARNING_MANAGEMENT_SYSTEM` | HTML5, CSS3, JS, Bootstrap 5, Python, Django, MySQL | `auspify_lms` | 1/1 PASS (MySQL) | 13 |

**Total Screenshots:** `64` (Desktop, Light/Dark themes, Mobile responsive views, CRUD/workflows, and live MySQL 8 table schemas).

---

## 2. Local Development Demo Accounts (Seeded via Management Commands)

> These accounts are created by each task's `seed_*` management command for local evaluation/demo only. Change passwords before any public deployment.

| Task | Port | Role | Username | Password |
| :--- | :---: | :--- | :--- | :--- |
| Task 1 | `8005` | Static Site | — | — |
| Task 2 | `8000` | Admin | `admin` | `Admin@2026!SMS` |
| Task 3 | `8001` | User / Admin | `demo_user` / `admin` | `Demo@2026!EXP` / `Admin@2026!EXP` |
| Task 4 | `8002` | Customer / Admin | `customer` / `admin` | `Shop@2026!CUST` / `Admin@2026!SHOP` |
| Task 5 | `8003` | Seeker / Employer / Admin | `seeker` / `employer` / `admin` | `Seek@2026!JOB` / `Emp@2026!JOB` / `Admin@2026!JOB` |
| Task 6 | `8004` | Student / Instructor / Admin | `student` / `instructor` / `admin` | `Stud@2026!LMS` / `Inst@2026!LMS` / `Admin@2026!LMS` |

---

## 3. How to Run Any Django Project (Tasks 2–6 on Windows PowerShell)

```powershell
# Example: Task 2 (repeat with TASK_3..TASK_6 folder & respective init_mysql.sql / seed command)
cd TASK_2_STUDENT_MANAGEMENT_SYSTEM\2_SOURCE_CODE
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 1. Create MySQL database
mysql -u root -p -e "source database/init_mysql.sql"

# 2. Configure environment variables
Copy-Item .env.example .env
notepad .env

# 3. Migrate, seed demo data, test, and run
python manage.py migrate
python manage.py seed_sample_data
python manage.py test
python manage.py runserver 127.0.0.1:8000
```

Task 1 (static portfolio):
```powershell
cd TASK_1_PERSONAL_PORTFOLIO\2_SOURCE_CODE
python -m http.server 8005 --bind 127.0.0.1
```

---

## 4. Security & Git Hygiene

- All real MySQL credentials and `DJANGO_SECRET_KEY` values stay strictly inside gitignored local `.env` files.
- Neither the GitHub repository nor the submission ZIP archive contains `.env`, `.git`, `media/`, `staticfiles/`, `__pycache__/`, or SQLite files.
- Each Django project uses Django password hashing, CSRF protection, ORM parameterized queries, server-side validation, and strict role-based/user-isolated access checks.
- Task 4 honestly implements **Cash on Delivery (COD)** with atomic stock decrements (no unverified payment gateway claimed).

---

## 5. Supporting Documents Index

- `README.md` / `INTERNSHIP_README.md` — Master repository overview
- `SUBMISSION_REPORT.md` — This final submission report
- `QA_AND_PERFORMANCE_REPORT.md` — Testing, accessibility, and Web Performance report
- `TASK_X_.../2_SOURCE_CODE/README.md` — Individual setup, testing & screenshot guides
- `TASK_X_.../2_SOURCE_CODE/database/init_mysql.sql` & `schema_reference.md` — MySQL setup scripts and ERDs
- `TASK_X_.../2_SOURCE_CODE/.env.example` & `requirements.txt` — Environment templates and dependencies
- `TASK_X_.../1_SCREENSHOTS/` — Verified screenshots for all 6 tasks
