# Food Truck Operations Data Model

*Mobile vendor, fixed menu, unpredictable locations.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/food_truck_operations_data_model)

## How it went

| | |
|---|---|
| Solved | 2026-11-03 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Dimension Tables, Fact Tables, Foreign Keys, Grain Definition, Junction Tables, Many-to-Many, Metric Additivity, One-to-Many, Primary Keys, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_order_lines {
        BIGINT order_line_key PK
        UUID order_id FK
        BIGINT product_key FK
        INT quantity
        DECIMAL line_revenue
        DECIMAL line_discount
        BIGINT truck_key FK
        BIGINT customer_key FK
        BIGINT operating_location_key FK
        TIMESTAMP order_timestamp
    }
    fct_orders {
        UUID order_id PK
        BIGINT customer_key FK
        VARCHAR payment_method
        DECIMAL order_revenue
        DECIMAL order_discount
        BIGINT truck_key FK
        BIGINT operating_location_key FK
        unspecified order_timestamp
    }
    dim_customers {
        BIGINT customer_key PK
        UUID customer_id UK
        VARCHAR customer_name
        CHAR customer_sex
    }
    dim_menus {
        BIGINT menu_key PK
        UUID menu_id
        VARCHAR menu_type
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_operating_locations {
        BIGINT operating_location_key PK
        VARCHAR location_name
        DECIMAL gps_latitude
        DECIMAL gps_longitude
        VARCHAR city
        VARCHAR state
        VARCHAR country
        BOOLEAN is_active
    }
    dim_trucks {
        BIGINT truck_key PK
        UUID truck_id UK
        VARCHAR plate_number
        BIGINT menu_key FK
        FLOAT mpg
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_truck_operators {
        BIGINT operator_key PK
        UUID operator_id
        VARCHAR operator_name
        DECIMAL salary
        BIGINT truck_key FK
        TIMESTAMP registered_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_products {
        BIGINT product_key PK
        UUID product_id
        VARCHAR category
        TIMESTAMP added_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    bridge_menu_listings {
        BIGINT menu_listing_key PK
        BIGINT menu_key FK
        BIGINT product_key FK
        DECIMAL selling_price
        DECIMAL unit_cost
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_customers only one optionally to one or more fct_order_lines : "customer_key"
    dim_customers only one optionally to one or more fct_orders : "customer_key"
    dim_operating_locations only one optionally to one or more fct_orders : "operating_location_key"
    dim_operating_locations only one optionally to one or more fct_order_lines : "operating_location_key"
    dim_trucks only one optionally to one or more fct_order_lines : "truck_key"
    dim_trucks only one optionally to one or more fct_orders : "truck_key"
    fct_orders only one optionally to one or more fct_order_lines : "order_id"
    dim_trucks only one optionally to one or more dim_truck_operators : "truck_key"
    dim_products only one optionally to one or more fct_order_lines : "product_key"
    dim_products only one optionally to one or more bridge_menu_listings : "product_key"
    dim_menus only one optionally to one or more bridge_menu_listings : "menu_key"
    dim_menus only one optionally to one or more dim_trucks : "menu_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
