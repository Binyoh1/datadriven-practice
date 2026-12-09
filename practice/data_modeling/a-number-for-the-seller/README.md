# A Number for the Seller

*They want a total. Give them the right schema first.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/a_number_for_the_seller)

## How it went

| | |
|---|---|
| Solved | 2026-10-18 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Dimension Tables, Fact Tables, Foreign Keys, Grain Definition, Metric Additivity, One-to-Many, Pre-Aggregation, Primary Keys, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_sales {
        UUID sales_line_id
        UUID sale_id
        UUID listing_version_id FK
        UUID seller_id FK
        TIMESTAMP sold_at
        INT units_sold
        DECIMAL amount
    }
    dim_sellers {
        UUID seller_id PK
        VARCHAR seller_name
        TIMESTAMP registered_on
    }
    dim_listings {
        UUID listing_version_id PK
        UUID listing_id
        UUID seller_id FK
        UUID product_id
        VARCHAR product_name
        DECIMAL unit_price
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
        BOOLEAN is_active
    }
    dim_sellers only one optionally to zero or more dim_listings : "seller_id"
    dim_sellers only one optionally to zero or more fct_sales : "seller_id"
    dim_listings only one optionally to zero or more fct_sales : "listing_version_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
