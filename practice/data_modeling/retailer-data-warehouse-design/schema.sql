CREATE TABLE fct_order_lines (
    order_line_key BIGINT,
    order_id UUID,
    product_key BIGINT,
    customer_key BIGINT,
    seller_key BIGINT,
    delivery_location_key BIGINT,
    quantity INT,
    gross_amount DECIMAL,
    discount_amount DECIMAL,
    order_timestamp TIMESTAMP,
    PRIMARY KEY (order_line_key)
);

CREATE TABLE fct_refund_lines (
    refund_line_key BIGINT,
    refund_id UUID,
    refund_location_key BIGINT,
    product_key BIGINT,
    customer_key BIGINT,
    seller_key BIGINT,
    refund_timestamp TIMESTAMP,
    refund_quantity INT,
    refund_amount DECIMAL,
    refund_date_key INT
);

CREATE TABLE dim_locations (
    location_key BIGINT,
    city VARCHAR,
    state_or_province VARCHAR,
    country VARCHAR,
    PRIMARY KEY (location_key)
);

CREATE TABLE dim_customers (
    customer_key BIGINT,
    customer_id UUID,
    customer_name VARCHAR,
    customer_email VARCHAR,
    sex CHAR,
    subscription_tier_key INT,
    customer_location_key BIGINT,
    registered_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    PRIMARY KEY (customer_key)
);

CREATE TABLE dim_sellers (
    seller_key BIGINT,
    seller_id UUID,
    seller_name VARCHAR,
    seller_email VARCHAR,
    status VARCHAR,
    seller_location_key BIGINT,
    registered_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (seller_key)
);

CREATE TABLE dim_products (
    product_key BIGINT,
    product_id UUID,
    product_name VARCHAR,
    category VARCHAR,
    unit_price DECIMAL,
    unit_cost DECIMAL,
    added_on TIMESTAMP,
    PRIMARY KEY (product_key),
    UNIQUE (product_id)
);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (delivery_location_key) REFERENCES dim_locations (location_key);

ALTER TABLE dim_customers
    ADD FOREIGN KEY (customer_location_key) REFERENCES dim_locations (location_key);

ALTER TABLE dim_sellers
    ADD FOREIGN KEY (seller_location_key) REFERENCES dim_locations (location_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (seller_key) REFERENCES dim_sellers (seller_key);

ALTER TABLE fct_refund_lines
    ADD FOREIGN KEY (seller_key) REFERENCES dim_sellers (seller_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (product_key) REFERENCES dim_products (product_key);

ALTER TABLE fct_refund_lines
    ADD FOREIGN KEY (product_key) REFERENCES dim_products (product_key);

ALTER TABLE fct_refund_lines
    ADD FOREIGN KEY (refund_location_key) REFERENCES dim_locations (location_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);

ALTER TABLE fct_refund_lines
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);
