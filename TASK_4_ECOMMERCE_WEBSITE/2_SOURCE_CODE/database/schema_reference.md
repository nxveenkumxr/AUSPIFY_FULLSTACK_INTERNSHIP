# Database Schema — E-Commerce Website (MySQL)

Database name: `auspify_ecommerce`

```mermaid
erDiagram
    AUTH_USER ||--|| CUSTOMER_PROFILE : "has"
    AUTH_USER ||--o{ CART_ITEM : "adds"
    AUTH_USER ||--o{ ORDER : "places"
    CATEGORY ||--o{ PRODUCT : "contains"
    PRODUCT ||--o{ CART_ITEM : "in"
    ORDER ||--o{ ORDER_ITEM : "includes"
    PRODUCT ||--o{ ORDER_ITEM : "referenced by"

    CATEGORY {
        int id PK
        varchar name UK
        varchar slug UK
        text description
    }
    PRODUCT {
        int id PK
        int category_id FK
        varchar name
        varchar slug UK
        text description
        varchar image
        decimal price
        int stock_quantity
        boolean is_available
    }
    CART_ITEM {
        int id PK
        int user_id FK
        int product_id FK
        int quantity
    }
    ORDER {
        int id PK
        varchar order_number UK
        int customer_id FK
        varchar customer_name
        varchar customer_email
        varchar customer_phone
        text delivery_address
        varchar payment_method
        decimal total_amount
        varchar status
        datetime created_at
    }
    ORDER_ITEM {
        int id PK
        int order_id FK
        int product_id FK
        varchar product_name
        decimal unit_price
        int quantity
        decimal line_total
    }
```

## Notes
- Checkout executes inside `transaction.atomic()` and validates stock quantity before decrementing inventory.
- Payment method is **Cash on Delivery** (no unverified external payment gateway claimed).
