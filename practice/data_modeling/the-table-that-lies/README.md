# The Table That Lies

*Every query comes out wrong. The data is all there.*

[Data Modeling · Easy · on DataDriven](https://datadriven.io/problems/the_table_that_lies)

## How it went

| | |
|---|---|
| Solved | 2026-11-12 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Cardinality, Denormalization, Dimension Tables, Entities, Fact Tables, 1NF, Foreign Keys, Grain Definition, Junction Tables, Many-to-Many, Metric Additivity, One-to-Many, Primary Keys, 2NF, Star Schema, Surrogate Keys, 3NF |

## The design

```mermaid
erDiagram
    session_lines {
        UUID session_line_id PK
        UUID session_id FK
        UUID service_id FK
        INT quantity
        DECIMAL line_amount
    }
    sessions {
        UUID session_id PK
        UUID client_id FK
        UUID store_id FK
        UUID stylist_id FK
        DECIMAL session_amount
        TIMESTAMP session_start_timestamp
        TIMESTAMP session_end_timestamp
    }
    sales_lines {
        UUID sale_line_id PK
        UUID sale_id FK
        UUID product_id FK
        INT quantity
        DECIMAL line_amount
    }
    sales {
        UUID sale_id PK
        UUID client_id FK
        UUID store_id FK
        UUID stylist_id FK
        DECIMAL sale_amount
        TIMESTAMP sale_timestamp
    }
    clients {
        UUID client_id PK
        VARCHAR client_name
        VARCHAR client_email
        VARCHAR client_phone
    }
    stores {
        UUID store_id PK
        VARCHAR store_address
        VARCHAR city
        VARCHAR state
        VARCHAR country
        TIMESTAMP opened_at
        BOOLEAN is_active
    }
    stylists {
        UUID stylist_id PK
        VARCHAR stylist_name
        UUID store_id FK
        UUID manager_id
        DECIMAL salary
        TIMESTAMP joined_at
        BOOLEAN is_active
    }
    products {
        UUID product_id PK
        VARCHAR sku UK
        VARCHAR product_name
        VARCHAR product_category
        DECIMAL unit_price
        DECIMAL unit_cost
        TIMESTAMP added_at
    }
    services {
        UUID service_id PK
        VARCHAR service_name
        VARCHAR service_category
        DECIMAL unit_price
        TIMESTAMP added_at
    }
    sessions only one optionally to one or more session_lines : "session_id"
    sales only one optionally to one or more sales_lines : "sale_id"
    clients only one optionally to one or more sessions : "client_id"
    clients only one optionally to one or more sales : "client_id"
    stores only one optionally to one or more sales : "store_id"
    stores only one optionally to one or more sessions : "store_id"
    stores only one optionally to one or more stylists : "store_id"
    stylists only one optionally to one or more sessions : "stylist_id"
    stylists only one optionally to one or more sales : "stylist_id"
    products only one optionally to one or more sales_lines : "product_id"
    services only one optionally to one or more session_lines : "service_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
