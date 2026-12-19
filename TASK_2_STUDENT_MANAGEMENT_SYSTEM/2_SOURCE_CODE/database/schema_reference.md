# Database Schema — Student Management System (MySQL)

Database name: `auspify_student_mgmt` (managed via Django ORM migrations).

```mermaid
erDiagram
    DEPARTMENT ||--o{ STUDENT : "has"
    STUDENT ||--o{ ATTENDANCE : "logs"
    STUDENT ||--o{ ACADEMIC_RECORD : "earns"

    DEPARTMENT {
        int id PK
        varchar name UK
        varchar code UK
        text description
        datetime created_at
    }

    STUDENT {
        int id PK
        varchar student_id UK
        varchar full_name
        varchar email UK
        varchar phone_number
        varchar gender
        date date_of_birth
        int department_id FK
        smallint year_of_study
        text address
        varchar profile_image
        date admission_date
        datetime created_at
        datetime updated_at
    }

    ATTENDANCE {
        int id PK
        int student_id FK
        date date
        varchar status
        varchar remarks
        datetime created_at
    }

    ACADEMIC_RECORD {
        int id PK
        int student_id FK
        smallint semester
        varchar subject_code
        varchar subject_name
        decimal marks_obtained
        decimal max_marks
        varchar grade
        varchar remarks
        datetime created_at
    }
```

## Constraints
- `STUDENT.student_id` and `STUDENT.email` are unique.
- `DEPARTMENT.name` and `DEPARTMENT.code` are unique.
- `ATTENDANCE` has a unique constraint on `(student_id, date)` so a student cannot have duplicate attendance entries on the same day.
- `ACADEMIC_RECORD` has a unique constraint on `(student_id, semester, subject_code)` to prevent duplicate subject entries in the same semester.
- `DELETE` on `Department` uses `PROTECT` so departments with enrolled students cannot be deleted accidentally.
- `DELETE` on `Student` uses `CASCADE` to remove linked attendance and academic records cleanly.
