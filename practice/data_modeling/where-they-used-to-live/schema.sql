/* updates: upsert */
CREATE TABLE dim_customers (
    customer_id UUID,
    first_name VARCHAR,
    last_name VARCHAR,
    email VARCHAR,
    created_at TIMESTAMP,
    PRIMARY KEY (customer_id)
);

/* updates: append */
CREATE TABLE customer_address_history (
    address_key BIGINT,
    customer_id UUID,
    address_line VARCHAR,
    postal_code VARCHAR,
    city VARCHAR,
    state VARCHAR,
    country VARCHAR,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (address_key)
);

ALTER TABLE customer_address_history
    ADD FOREIGN KEY (customer_id) REFERENCES dim_customers (customer_id);
