CREATE TABLE dim_customers (
    customer_version_id UUID,
    customer_id UUID,
    address_line VARCHAR,
    city VARCHAR,
    state_or_province VARCHAR,
    postal_code VARCHAR,
    country VARCHAR,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (customer_version_id)
);
