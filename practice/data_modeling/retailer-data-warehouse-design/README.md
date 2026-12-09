# Retailer Data Warehouse Design

*Queries are crawling. The analysts are not happy.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/retailer_data_warehouse_design)

## How it went

| | |
|---|---|
| Solved | 2026-10-31 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Denormalization, Dimension Tables, Fact Tables, Foreign Keys, Grain Definition, Metric Additivity, One-to-Many, Primary Keys, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_order_lines {
        BIGINT order_line_key PK
        UUID order_id FK
        BIGINT product_key FK
        BIGINT customer_key FK
        BIGINT seller_key FK
        BIGINT delivery_location_key FK
        INT quantity
        DECIMAL gross_amount
        DECIMAL discount_amount
        TIMESTAMP order_timestamp
    }
    fct_refund_lines {
        BIGINT refund_line_key
        UUID refund_id
        BIGINT refund_location_key FK
        BIGINT product_key FK
        BIGINT customer_key FK
        BIGINT seller_key FK
        TIMESTAMP refund_timestamp
        INT refund_quantity
        DECIMAL refund_amount
        INT refund_date_key FK
    }
    dim_locations {
        BIGINT location_key PK
        VARCHAR city
        VARCHAR state_or_province
        VARCHAR country
    }
    dim_customers {
        BIGINT customer_key PK
        UUID customer_id
        VARCHAR customer_name
        VARCHAR customer_email
        CHAR sex
        INT subscription_tier_key
        BIGINT customer_location_key FK
        TIMESTAMP registered_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
    }
    dim_sellers {
        BIGINT seller_key PK
        UUID seller_id
        VARCHAR seller_name
        VARCHAR seller_email
        VARCHAR status
        BIGINT seller_location_key FK
        TIMESTAMP registered_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_products {
        BIGINT product_key PK
        UUID product_id UK
        VARCHAR product_name
        VARCHAR category
        DECIMAL unit_price
        DECIMAL unit_cost
        TIMESTAMP added_on
    }
    dim_locations only one optionally to zero or more fct_order_lines : "delivery_location_key = location_key"
    dim_locations only one optionally to zero or more dim_customers : "customer_location_key = location_key"
    dim_locations only one optionally to zero or more dim_sellers : "seller_location_key = location_key"
    dim_sellers only one optionally to zero or more fct_order_lines : "seller_key"
    dim_sellers only one optionally to zero or more fct_refund_lines : "seller_key"
    dim_products only one optionally to one or more fct_order_lines : "product_key"
    dim_products only one optionally to zero or more fct_refund_lines : "product_key"
    dim_locations only one optionally to zero or more fct_refund_lines : "refund_location_key = location_key"
    dim_customers only one optionally to zero or more fct_order_lines : "customer_key"
    dim_customers only one optionally to zero or more fct_refund_lines : "customer_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
