# The Sales Architecture

*Numbers are easy. Making them queryable at scale is the real job.*

[Data Modeling · Easy · on DataDriven](https://datadriven.io/problems/the_sales_architecture)

## How it went

| | |
|---|---|
| Solved | 2026-11-17 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Denormalization, Dimension Tables, Fact Tables, Foreign Keys, Grain Definition, Metric Additivity, One-to-Many, Primary Keys, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_order_lines {
        BIGINT order_line_key PK
        UUID order_id FK
        BIGINT customer_key FK
        BIGINT seller_key FK
        BIGINT product_key FK
        INT quantity
        DECIMAL sales_amount
        VARCHAR shipping_address
        TIMESTAMP order_timestamp
    }
    fct_orders {
        UUID order_id PK
        BIGINT customer_key FK
        DECIMAL order_sales_amount
        VARCHAR shipping_address
        BIGINT shipping_geography_key FK
        TIMESTAMP order_timestamp
        INT order_date_key FK
        INT shipping_date_key FK
        INT delivery_date_key FK
    }
    dim_customers {
        BIGINT customer_key PK
        UUID customer_id
        VARCHAR customer_name
        VARCHAR customer_email
        VARCHAR registered_address
        BIGINT registered_geography_key FK
        TIMESTAMP registered_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_sellers {
        BIGINT seller_key PK
        UUID seller_id
        VARCHAR seller_name
        VARCHAR seller_email
        VARCHAR seller_address
        BIGINT seller_geography_key FK
        TIMESTAMP registered_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_products {
        BIGINT product_key PK
        UUID product_id UK
        VARCHAR sku
        VARCHAR product_name
        VARCHAR product_category
        DECIMAL unit_price
        DECIMAL unit_cost
        BOOLEAN is_active
    }
    dim_geography {
        BIGINT geography_key PK
        VARCHAR city
        VARCHAR state
        VARCHAR country
    }
    dim_date {
        INT date_key PK
        DATE calendar_date
        INT month_num
        VARCHAR month_name
        CHAR quarter
        INT year
        CHAR year_month
    }
    fct_orders only one optionally to one or more fct_order_lines : "order_id"
    dim_sellers only one optionally to zero or more fct_order_lines : "seller_key"
    dim_customers only one optionally to zero or more fct_orders : "customer_key"
    dim_products only one optionally to zero or more fct_order_lines : "product_key"
    dim_geography only one optionally to zero or more dim_customers : "registered_geography_key = geography_key"
    dim_geography only one optionally to zero or more fct_orders : "shipping_geography_key = geography_key"
    dim_geography only one optionally to zero or more dim_sellers : "seller_geography_key = geography_key"
    dim_date only one optionally to zero or more fct_orders : "order_date_key = date_key"
    dim_date only one optionally to zero or more fct_orders : "shipping_date_key = date_key"
    dim_date only one optionally to zero or more fct_orders : "delivery_date_key = date_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
