# Every Line Remembered

*Customers move, products relaunch, and some stores have no address. Reshape the tables so nothing gets forgotten.*

[Data Modeling · Easy · on DataDriven](https://datadriven.io/problems/every_line_remembered)

## How it went

| | |
|---|---|
| Solved | 2026-11-11 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Denormalization, Dimension Tables, Entities, Fact Tables, Foreign Keys, Grain Definition, Metric Additivity, One-to-Many, Primary Keys, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    dim_regions {
        BIGINT region_key PK
        VARCHAR city
        VARCHAR state
        VARCHAR country
    }
    dim_customer {
        BIGINT customer_key PK
        UUID customer_id
        VARCHAR customer_name
        VARCHAR customer_email
        VARCHAR address_line
        BIGINT region_key FK
        TIMESTAMP registered_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_sales_channels {
        INT channel_key PK
        VARCHAR channel_name
        VARCHAR channel_type
    }
    dim_stores {
        BIGINT store_key PK
        UUID store_id UK
        VARCHAR store_name
        VARCHAR store_type
        VARCHAR store_address
        BIGINT region_key FK
        TIMESTAMP opened_on
        BOOLEAN is_active
    }
    dim_employees {
        BIGINT employee_key PK
        UUID employee_id
        VARCHAR employee_name
        VARCHAR position
        BIGINT store_key FK
        BIGINT manager_key
        TIMESTAMP joined_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_products {
        BIGINT product_key PK
        UUID product_id
        VARCHAR product_name
        VARCHAR category
        DECIMAL unit_price
        DECIMAL unit_cost
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_date {
        INT date_key PK
        DATE calendar_date
        INT month_num
        VARCHAR month_name
        INT quarter_num
        CHAR quarter
        INT year
        CHAR year_month
    }
    fct_sales_lines {
        BIGINT sales_line_key PK
        UUID sale_id FK
        BIGINT product_key FK
        BIGINT customer_key FK
        INT quantity
        DECIMAL gross_amount
        VARCHAR delivery_address_line
        BIGINT delivery_region_key FK
        INT sale_date_key FK
        TIMESTAMP sale_timestamp
    }
    fct_sales {
        UUID sale_id PK
        BIGINT customer_key FK
        BIGINT store_key FK
        BIGINT employee_key FK
        DECIMAL gross_amount
        VARCHAR payment_method
        unspecified channel_key FK
        INT order_date_key FK
        INT shipping_date_key FK
        INT delivery_date_key FK
    }
    dim_regions only one optionally to one or more dim_customer : "region_key"
    dim_regions only one optionally to zero or more dim_stores : "region_key"
    dim_stores only one optionally to one or more dim_employees : "store_key"
    dim_products only one optionally to one or more fct_sales_lines : "product_key"
    dim_regions only one optionally to one or more fct_sales_lines : "delivery_region_key = region_key"
    dim_date only one optionally to zero or more fct_sales_lines : "sale_date_key = date_key"
    dim_date only one optionally to zero or more fct_sales : "order_date_key = date_key"
    dim_date only one optionally to zero or more fct_sales : "shipping_date_key = date_key"
    dim_date only one optionally to zero or more fct_sales : "delivery_date_key = date_key"
    dim_sales_channels only one optionally to zero or more fct_sales : "channel_key"
    fct_sales only one optionally to one or more fct_sales_lines : "sale_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
