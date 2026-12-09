CREATE TABLE fct_order_lines (
    order_line_key BIGINT,
    order_id UUID,
    customer_key BIGINT,
    product_key BIGINT,
    quantity INT,
    line_amount DECIMAL,
    shipping_address VARCHAR,
    order_timestamp TIMESTAMP,
    delivery_timestamp TIMESTAMP,
    PRIMARY KEY (order_line_key)
);

/* updates: append */
CREATE TABLE dim_customers (
    customer_key BIGINT,
    customer_id UUID,
    customer_name VARCHAR,
    email VARCHAR,
    registered_address VARCHAR,
    membership_tier VARCHAR,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (customer_key)
);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);
