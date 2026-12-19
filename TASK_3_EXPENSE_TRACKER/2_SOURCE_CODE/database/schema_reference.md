# Database Schema — Expense Tracker (MySQL)

Database name: `auspify_expense_tracker`

```mermaid
erDiagram
    AUTH_USER ||--o{ CATEGORY : "owns"
    AUTH_USER ||--o{ TRANSACTION : "records"
    CATEGORY ||--o{ TRANSACTION : "classifies"

    CATEGORY {
        int id PK
        int user_id FK
        varchar name
        varchar category_type
        varchar color
        datetime created_at
    }

    TRANSACTION {
        int id PK
        int user_id FK
        int category_id FK
        varchar transaction_type
        decimal amount
        varchar description
        date transaction_date
        varchar payment_method
        datetime created_at
        datetime updated_at
    }
```

## Constraints & Security
- Unique constraint on `(user_id, name, category_type)` prevents duplicate categories for the same user.
- Every category and transaction query is strictly filtered by `user=request.user`.
- `DELETE` on `Category` uses `PROTECT` so categories linked to transactions cannot be deleted accidentally.
- `amount` is validated to be strictly greater than `0`.
