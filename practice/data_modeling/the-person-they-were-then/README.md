# The Person They Were Then

*That ad met a different you*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/the_person_they_were_then)

## How it went

| | |
|---|---|
| Solved | 2026-10-27 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Denormalization, Dimension Tables, Fact Tables, Foreign Keys, Grain Definition, Metric Additivity, One-to-Many, Primary Keys, SCD Strategy, SCD Type 2, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_ad_impressions {
        UUID impression_key PK
        UUID impression_id UK
        UUID user_key FK
        UUID channel_key FK
        UUID device_location_key FK
        INT date_key FK
        TIMESTAMP impression_timestamp
        DECIMAL revenue_amount
        CHAR currency_code
        BOOLEAN click_indicator
    }
    dim_channels {
        UUID channel_key PK
        VARCHAR channel_name
        VARCHAR channel_type
    }
    dim_users {
        UUID user_key PK
        UUID user_id UK
        VARCHAR username
        UUID subscription_tier_key FK
        UUID registered_location_key FK
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_locations {
        UUID location_key PK
        VARCHAR city
        VARCHAR state_or_province
        VARCHAR country
    }
    dim_subscription_tiers {
        UUID subsciption_tier_key PK
        VARCHAR tier_name
        DECIMAL monthly_pricing
    }
    dim_date {
        INT date_key PK
        DATE calendar_date
        INT month_num
        VARCHAR calendar_month
        INT quarter_num
        INT calendar_year
    }
    dim_channels only one optionally to zero or more fct_ad_impressions : "channel_key"
    dim_users only one optionally to one or more fct_ad_impressions : "user_key"
    dim_locations only one optionally to zero or more fct_ad_impressions : "device_location_key = location_key"
    dim_locations only one optionally to one or more dim_users : "registered_location_key = location_key"
    dim_subscription_tiers only one optionally to zero or more dim_users : "subscription_tier_key = subsciption_tier_key"
    dim_date only one optionally to zero or more fct_ad_impressions : "date_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
