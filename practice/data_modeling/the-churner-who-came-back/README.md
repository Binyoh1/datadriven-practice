# The Churner Who Came Back

*They cancelled. They came back. The report has to tell both stories correctly.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/the_churner_who_came_back)

## How it went

| | |
|---|---|
| Solved | 2026-12-09 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Dimension Tables, Entities, Fact Tables, Foreign Keys, Grain Definition, Key Generation, Many-to-Many, Metric Additivity, OLAP Cubes, One-to-Many, Primary Keys, SCD Type 2, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    dim_subscribers {
        BIGINT subscriber_key PK
        UUID subbscriber_id UK
        VARCHAR subscriber_name
        VARCHAR email
        TIMESTAMP registered_at
        VARCHAR account_status
    }
    dim_subscription_tiers {
        INT tier_key PK
        UUID tier_id UK
        VARCHAR tier_name
        TEXT tier_description
        TIMESTAMP created_at
    }
    dim_subscription_plans {
        INT plan_key PK
        UUID plan_id UK
        INT tier_key FK
        VARCHAR plan_name
        VARCHAR plan_type
        VARCHAR billing_period
        INT max_headcount
        TIMESTAMP created_at
    }
    dim_regions {
        BIGINT region_key PK
        VARCHAR city
        VARCHAR state_province
        CHAR country_code
        VARCHAR country
        VARCHAR reporting_region
    }
    dim_subscriptions {
        BIGINT subscription_key PK
        UUID subscription_id UK
        BIGINT subscriber_key FK
        INT original_plan_key FK
        BIGINT prev_subscription_key FK
        TIMESTAMP started_at
        TIMESTAMP ended_at
        VARCHAR subscription_status
        TIMESTAMP created_at
    }
    fct_subscription_events {
        BIGINT event_key PK
        UUID event_id UK
        BIGINT subscription_key FK
        VARCHAR event_type
        INT prev_plan_key FK
        INT new_plan_key FK
        TIMESTAMP recorded_at
        TIMESTAMP effective_at
    }
    fct_monthly_snapshots {
        BIGINT snapshot_key PK
        DATE snapshot_date
        BIGINT subscription_key FK
        INT plan_key FK
        BIGINT region_key FK
        VARCHAR subscription_status
        DECIMAL mrr_amount
        CHAR currency_code
    }
    dim_plan_prices {
        INT price_key PK
        INT plan_key FK
        BIGINT region_key FK
        DECIMAL amount
        VARCHAR billing_period
        TIMESTAMP effective_from
        TIMESTAMP effective_to
        BOOLEAN is_current
    }
    dim_subscription_tiers only one optionally to one or more dim_subscription_plans : "tier_key"
    dim_subscribers only one optionally to one or more dim_subscriptions : "subscriber_key"
    dim_subscription_plans only one optionally to zero or more dim_subscriptions : "original_plan_key = plan_key"
    dim_subscriptions only one optionally to one or more fct_subscription_events : "subscription_key"
    dim_subscription_plans only one optionally to zero or more fct_subscription_events : "prev_plan_key = plan_key"
    dim_subscription_plans only one optionally to zero or more fct_subscription_events : "new_plan_key = plan_key"
    dim_subscriptions only one optionally to zero or more fct_monthly_snapshots : "subscription_key"
    dim_subscription_plans only one optionally to zero or more fct_monthly_snapshots : "plan_key"
    dim_regions only one optionally to zero or more fct_monthly_snapshots : "region_key"
    dim_subscription_plans only one optionally to one or more dim_plan_prices : "plan_key"
    dim_regions only one optionally to one or more dim_plan_prices : "region_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
