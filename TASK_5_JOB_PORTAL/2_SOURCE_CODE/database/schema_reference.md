# Database Schema — Job Portal (MySQL)

Database name: `auspify_job_portal`

```mermaid
erDiagram
    AUTH_USER ||--|| USER_PROFILE : "has role"
    AUTH_USER ||--o{ JOB : "posts (employer)"
    JOB ||--o{ APPLICATION : "receives"
    AUTH_USER ||--o{ APPLICATION : "submits (seeker)"

    USER_PROFILE {
        int id PK
        int user_id FK
        varchar role
        varchar phone
        varchar location
        text bio
        varchar skills
        varchar resume
        varchar company_name
        varchar company_website
    }
    JOB {
        int id PK
        int employer_id FK
        varchar title
        varchar company_name
        text description
        varchar required_skills
        varchar location
        decimal salary_min
        decimal salary_max
        varchar job_type
        varchar experience_level
        date application_deadline
        varchar status
    }
    APPLICATION {
        int id PK
        int job_id FK
        int applicant_id FK
        text cover_letter
        varchar resume
        varchar status
        datetime applied_at
    }
```
