# The Balance Always Reconciles

*Money out, payments back. The balance has to be exact.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/the_balance_always_reconciles)

## How it went

| | |
|---|---|
| Solved | 2026-12-07 |
| Accepted | on the first submission |
| Hints | none |
| Concepts | Attributes, Constraints, Entities, 1NF, Foreign Keys, Grain Definition, Immutable Logs, Key Generation, Metric Additivity, One-to-Many, Primary Keys, 2NF, Surrogate Keys, 3NF |

## The design

```mermaid
erDiagram
    fct_transactions {
        BIGINT transaction_key PK
        UUID transaction_id UK
        BIGINT loan_key FK
        BIGINT loan_installment_key FK
        DECIMAL amount
        TIMESTAMP paid_on
        VARCHAR transaction_status
        VARCHAR transaction_type
    }
    fct_loans {
        BIGINT loan_key PK
        UUID loan_id UK
        BIGINT customer_key FK
        INT loan_product_key FK
        DECIMAL loan_amount
        TIMESTAMP provided_on
        DATE maturity_date
        DECIMAL interest_rate
        INT term_length
        VARCHAR loan_status
    }
    dim_customers {
        BIGINT customer_key PK
        UUID customer_id
        VARCHAR customer_name
        VARCHAR email
        DATE birth_date
        VARCHAR sex
        VARCHAR registered_address
        VARCHAR country
        TIMESTAMP valid_from
        TIMESTAMP valid_to
    }
    dim_loan_products {
        INT loan_product_key PK
        VARCHAR loan_product
        DECIMAL standard_interest_rate
        INT standard_term_length
        VARCHAR standard_term_unit
    }
    fct_loan_installments {
        BIGINT installment_key PK
        UUID installment_id UK
        BIGINT loan_key FK
        INT installment_number
        DATE due_date
        DECIMAL principal_due
        DECIMAL interest_due
        DECIMAL total_amount_due
        unspecified installment_status
    }
    dim_customers only one optionally to one or more fct_loans : "customer_key"
    dim_loan_products only one optionally to zero or more fct_loans : "loan_product_key"
    fct_loans only one optionally to one or more fct_loan_installments : "loan_key"
    fct_loan_installments only one optionally to zero or more fct_transactions : "loan_installment_key = installment_key"
    fct_loans only one optionally to zero or more fct_transactions : "loan_key"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
