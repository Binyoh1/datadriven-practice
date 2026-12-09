# Where Everyone Was

*People move. Sometimes twice in a month. How do you remember where everyone was, and when?*

[Data Modeling · Easy · on DataDriven](https://datadriven.io/problems/where_everyone_was)

## How it went

| | |
|---|---|
| Solved | 2026-10-19 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Entities, Foreign Keys, Junction Tables, Many-to-Many, One-to-Many, Primary Keys, SCD Strategy, SCD Type 2, Surrogate Keys |

## The design

```mermaid
erDiagram
    dim_customers {
        UUID customer_version_id PK
        UUID customer_id
        VARCHAR address_line
        VARCHAR city
        VARCHAR state_or_province
        VARCHAR postal_code
        VARCHAR country
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
