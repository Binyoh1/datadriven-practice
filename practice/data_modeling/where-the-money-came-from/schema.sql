CREATE TABLE fct_order_lines (
    order_line_key BIGINT,
    order_id UUID,
    customer_key BIGINT,
    seller_key BIGINT,
    product_key BIGINT,
    quantity INT,
    sales_amount DECIMAL,
    shipping_address VARCHAR,
    order_timestamp TIMESTAMP,
    PRIMARY KEY (order_line_key)
);

CREATE TABLE fct_orders (
    order_id UUID,
    customer_key BIGINT,
    order_sales_amount DECIMAL,
    shipping_address VARCHAR,
    shipping_geography_key BIGINT,
    order_timestamp TIMESTAMP,
    order_date_key INT,
    shipping_date_key INT,
    delivery_date_key INT,
    PRIMARY KEY (order_id)
);

CREATE TABLE dim_customers (
    customer_key BIGINT,
    customer_id UUID,
    customer_name VARCHAR,
    customer_email VARCHAR,
    registered_address VARCHAR,
    registered_geography_key BIGINT,
    registered_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (customer_key)
);

CREATE TABLE dim_sellers (
    seller_key BIGINT,
    seller_id UUID,
    seller_name VARCHAR,
    seller_email VARCHAR,
    seller_address VARCHAR,
    seller_geography_key BIGINT,
    registered_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (seller_key)
);

CREATE TABLE dim_products (
    product_key BIGINT,
    product_id UUID,
    sku VARCHAR,
    product_name VARCHAR,
    product_category VARCHAR,
    unit_price DECIMAL,
    unit_cost DECIMAL,
    is_active BOOLEAN,
    PRIMARY KEY (product_key),
    UNIQUE (product_id)
);

CREATE TABLE dim_geography (
    geography_key BIGINT,
    city VARCHAR,
    state VARCHAR,
    country VARCHAR,
    PRIMARY KEY (geography_key)
);

CREATE TABLE dim_date (
    date_key INT,
    calendar_date DATE,
    month_num INT,
    month_name VARCHAR,
    quarter CHAR,
    year INT,
    year_month CHAR,
    PRIMARY KEY (date_key)
);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (order_id) REFERENCES fct_orders (order_id);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (seller_key) REFERENCES dim_sellers (seller_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (product_key) REFERENCES dim_products (product_key);

ALTER TABLE dim_customers
    ADD FOREIGN KEY (registered_geography_key) REFERENCES dim_geography (geography_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (shipping_geography_key) REFERENCES dim_geography (geography_key);

ALTER TABLE dim_sellers
    ADD FOREIGN KEY (seller_geography_key) REFERENCES dim_geography (geography_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (order_date_key) REFERENCES dim_date (date_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (shipping_date_key) REFERENCES dim_date (date_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (delivery_date_key) REFERENCES dim_date (date_key);
