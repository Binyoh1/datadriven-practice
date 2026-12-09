# Personal Best

*Reps, sets, streaks, and personal bests. Gym rats love their stats.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/personal_best)

## How it went

| | |
|---|---|
| Solved | 2026-12-01 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Data Types, Entities, 1NF, Foreign Keys, Grain Definition, One-to-Many, Primary Keys, 2NF, 3NF |

## The design

```mermaid
erDiagram
    fct_workout_sets {
        BIGINT set_key PK
        BIGINT session_key FK
        BIGINT user_key FK
        INT exercise_key FK
        INT set_number
        VARCHAR status
        INT session_date_key FK
        TIMESTAMP start_time
        TIMESTAMP end_time
    }
    fct_set_measurements {
        BIGINT set_measurement_key PK
        BIGINT set_key FK
        VARCHAR metric_type
        DECIMAL metric_value
        VARCHAR metric_unit
    }
    dim_users {
        BIGINT user_key PK
        UUID user_id
        VARCHAR user_name
        VARCHAR email
        VARCHAR address
        BIGINT region_key FK
        TIMESTAMP registered_on
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_active
    }
    dim_exercises {
        INT exercise_key PK
        UUID exercise_id
        VARCHAR exercise_name
        VARCHAR category
        VARCHAR classification
        TIMESTAMP added_on
    }
    dim_date {
        INT date_key PK
        DATE date
        VARCHAR day_of_week
        INT weekday_num
        INT month_num
        VARCHAR month
        INT week_num
        INT year
    }
    dim_regions {
        BIGINT region_key PK
        VARCHAR city
        CHAR state_code
        VARCHAR satte
        CHAR country_code
        VARCHAR country
    }
    fct_workout_sets only one optionally to only one fct_set_measurements : "set_key"
    dim_users only one optionally to zero or more fct_workout_sets : "user_key"
    dim_exercises only one optionally to zero or more fct_workout_sets : "exercise_key"
    dim_date only one optionally to zero or more fct_workout_sets : "session_date_key = date_key"
    dim_regions only one optionally to zero or more dim_users : "region_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
