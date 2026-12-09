# The Credits Roll

*Searchable from every angle. Design it so nothing gets lost.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/the_credits_roll)

## How it went

| | |
|---|---|
| Solved | 2026-12-07 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Constraints, Data Types, Entities, 1NF, Foreign Keys, Junction Tables, Many-to-Many, Primary Keys, 2NF, Surrogate Keys, 3NF |

## The design

```mermaid
erDiagram
    movies {
        UUID movie_id PK
        VARCHAR title
        INT runtime_minutes
        DATE release_date
        INT release_year
        TIMESTAMP added_on
        UUID franchise_id FK
    }
    personnel {
        UUID personnel_id PK
        VARCHAR personnel_name
        DATE birth_date
        CHAR sex
    }
    genres {
        UUID genre_id PK
        VARCHAR genre_name
    }
    studios {
        UUID studio_id PK
        VARCHAR studio_name
        VARCHAR studio_hq_address
        INT founding_year
    }
    film_casts {
        UUID cast_id PK
        UUID movie_id FK
        UUID actor_id FK
        VARCHAR character_name
        INT bill_order
    }
    film_credits {
        UUID credit_id PK
        UUID movie_id FK
        UUID personnel_id FK
        VARCHAR job_title
    }
    movie_genres {
        UUID movie_genre_id PK
        UUID movie_id FK
        UUID genre_id FK
    }
    movie_studios {
        UUID movie_studio_id PK
        UUID movie_id FK
        UUID studio_id FK
    }
    franchises {
        UUID franchise_id PK
        VARCHAR franchise_name
    }
    movies only one optionally to one or more film_casts : "movie_id"
    personnel only one optionally to one or more film_casts : "actor_id = personnel_id"
    personnel only one optionally to one or more film_credits : "personnel_id"
    genres only one optionally to one or more movie_genres : "genre_id"
    movies only one optionally to one or more movie_genres : "movie_id"
    studios only one optionally to one or more movie_studios : "studio_id"
    movies only one optionally to one or more movie_studios : "movie_id"
    franchises only one optionally to zero or more movies : "franchise_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
