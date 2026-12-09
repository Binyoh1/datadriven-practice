# Where They Used to Live

*They moved. The data stayed behind.*

[Data Modeling · Easy · on DataDriven](https://datadriven.io/problems/where_they_used_to_live)

## How it went

| | |
|---|---|
| Solved | 2026-11-06 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Constraints, Entities, Foreign Keys, Junction Tables, Many-to-Many, One-to-Many, Primary Keys, SCD Type 2, Surrogate Keys, 3NF |

## The design

```mermaid
erDiagram
    dim_customers {
        UUID customer_id PK
        VARCHAR first_name
        VARCHAR last_name
        VARCHAR email
        TIMESTAMP created_at
    }
    customer_address_history {
        BIGINT address_key PK
        UUID customer_id FK
        VARCHAR address_line
        VARCHAR postal_code
        VARCHAR city
        VARCHAR state
        VARCHAR country
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_customers only one optionally to one or more customer_address_history : "customer_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
