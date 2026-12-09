# The Customer Who Changed

*She moved. She upgraded. She became someone new. The record has to keep up.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/the_customer_who_changed)

## How it went

| | |
|---|---|
| Solved | 2026-12-01 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Constraints, Dimension Tables, Entities, Fact Tables, Foreign Keys, Grain Definition, Metric Additivity, One-to-Many, Primary Keys, SCD Strategy, SCD Type 2, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_order_lines {
        BIGINT order_line_key PK
        UUID order_id
        BIGINT customer_key FK
        BIGINT product_key FK
        INT quantity
        DECIMAL line_amount
        VARCHAR shipping_address
        TIMESTAMP order_timestamp
        TIMESTAMP delivery_timestamp
    }
    dim_customers {
        BIGINT customer_key PK
        UUID customer_id
        VARCHAR customer_name
        VARCHAR email
        VARCHAR registered_address
        VARCHAR membership_tier
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_customers only one optionally to zero or more fct_order_lines : "customer_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
