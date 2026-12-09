# The Retail Blueprint

*One business. A thousand transactions. Only one layout survives the analytics layer.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/the_retail_blueprint)

## How it went

| | |
|---|---|
| Solved | 2026-10-19 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Denormalization, Dimension Tables, Fact Tables, Foreign Keys, Grain Definition, Metric Additivity, One-to-Many, Primary Keys, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_sales {
        UUID sales_line_key PK
        UUID sale_id
        UUID customer_key FK
        UUID product_key FK
        UUID sales_channel_key FK
        INT sale_date_key FK
        TIMESTAMP sale_time
        INT units_sold
        DECIMAL gross_sales_amount
    }
    dim_customers {
        UUID customer_key PK
        UUID customer_id UK
        VARCHAR customer_name
        DATE birth_date
        CHAR sex
        VARCHAR customer_segment
        UUID geography_key FK
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_geography {
        UUID geography_key PK
        VARCHAR address_line
        VARCHAR postal_code
        VARCHAR city
        VARCHAR state_or_province
        unspecified country
    }
    dim_products {
        UUID product_key PK
        UUID sku UK
        DECIMAL unit_price
        DECIMAL cost_price
        VARCHAR category
        VARCHAR sub_category
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    sales_channels {
        UUID sales_channel_key PK
        VARCHAR channel_name
        VARCHAR channel_type
    }
    dime_date {
        INT date_key PK
        DATE calendar_date
        INT day_of_month
        INT day_of_week
        INT month_number
        VARCHAR month_name
        INT quarter_number
        INT calendar_year
        CHAR year_month
    }
    dim_customers only one optionally to zero or more fct_sales : "customer_key"
    dim_geography only one optionally to one or more dim_customers : "geography_key"
    sales_channels only one optionally to zero or more fct_sales : "sales_channel_key"
    dime_date only one optionally to zero or more fct_sales : "sale_date_key = date_key"
    dim_products only one optionally to zero or more fct_sales : "product_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
