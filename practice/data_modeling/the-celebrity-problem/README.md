# The Celebrity Problem

*One post. A million notifications. Something has to give.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/the_celebrity_problem)

## How it went

| | |
|---|---|
| Solved | 2026-10-29 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Cardinality, Dimension Tables, Entities, Fact Tables, Foreign Keys, Grain Definition, Junction Tables, Many-to-Many, Metric Additivity, One-to-Many, Pre-Aggregation, Primary Keys, Star Schema, Surrogate Keys |

## The design

```mermaid
erDiagram
    fct_comment_events {
        BIGINT event_key PK
        UUID event_id UK
        UUID comment_id
        UUID post_id
        BIGINT post_key FK
        UUID actor_user_id
        BIGINT actor_user_key FK
        TEXT content
        TIMESTAMP event_timestamp
        TIMESTAMP ingested_at
    }
    dim_users {
        BIGINT user_key PK
        UUID user_id FK
        VARCHAR username
        VARCHAR status
        VARCHAR state
        VARCHAR country
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    fct_engagement_events {
        BIGINT event_key PK
        UUID event_id UK
        UUID post_id
        BIGINT post_key FK
        UUID actor_user_id
        INT engagement_type_key FK
        BIGINT actor_user_key FK
        TIMESTAMP event_timestamp
        TIMESTAMP ingested_at
    }
    fct_follow_events {
        BIGINT event_key PK
        UUID event_id
        UUID follower_id FK
        UUID followee_id FK
        VARCHAR action_type
        TIMESTAMP event_timestamp
        TIMESTAMP ingested_at
    }
    dim_users_current {
        UUID user_id PK
        VARCHAR username
    }
    dim_posts {
        BIGINT post_key PK
        UUID post_id
        UUID author_user_id FK
        TEXT content
        VARCHAR visibility
        TIMESTAMP posted_at
        TIMESTAMP valid_from
        TIMESTAMP valid_to
        BOOLEAN is_current
    }
    dim_engagement_types {
        INT engagement_type_key PK
        VARCHAR engagement_type
        VARCHAR category
    }
    dim_users only one optionally to zero or more fct_comment_events : "actor_user_key = user_key"
    dim_users only one optionally to zero or more fct_engagement_events : "actor_user_key = user_key"
    dim_users_current only one optionally to one or more dim_users : "user_id"
    dim_users_current only one optionally to zero or more fct_follow_events : "followee_id = user_id"
    dim_users_current only one optionally to zero or more fct_follow_events : "follower_id = user_id"
    dim_users_current only one optionally to zero or more dim_posts : "author_user_id = user_id"
    dim_posts only one optionally to zero or more fct_engagement_events : "post_key"
    dim_engagement_types only one optionally to zero or more fct_engagement_events : "engagement_type_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
