CREATE TABLE dim_regions (
    region_key BIGINT,
    city VARCHAR,
    state VARCHAR,
    country VARCHAR,
    PRIMARY KEY (region_key)
);

/* updates: append */
CREATE TABLE dim_customer (
    customer_key BIGINT,
    customer_id UUID,
    customer_name VARCHAR,
    customer_email VARCHAR,
    address_line VARCHAR,
    region_key BIGINT,
    registered_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (customer_key)
);

CREATE TABLE dim_sales_channels (
    channel_key INT,
    channel_name VARCHAR,
    channel_type VARCHAR,
    PRIMARY KEY (channel_key)
);

CREATE TABLE dim_stores (
    store_key BIGINT,
    store_id UUID,
    store_name VARCHAR,
    store_type VARCHAR,
    store_address VARCHAR,
    region_key BIGINT,
    opened_on TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (store_key),
    UNIQUE (store_id)
);

CREATE TABLE dim_employees (
    employee_key BIGINT,
    employee_id UUID,
    employee_name VARCHAR,
    position VARCHAR,
    store_key BIGINT,
    manager_key BIGINT,
    joined_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (employee_key)
);

/* updates: append */
CREATE TABLE dim_products (
    product_key BIGINT,
    product_id UUID,
    product_name VARCHAR,
    category VARCHAR,
    unit_price DECIMAL,
    unit_cost DECIMAL,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (product_key)
);

CREATE TABLE dim_date (
    date_key INT,
    calendar_date DATE,
    month_num INT,
    month_name VARCHAR,
    quarter_num INT,
    quarter CHAR,
    year INT,
    year_month CHAR,
    PRIMARY KEY (date_key)
);

CREATE TABLE fct_sales_lines (
    sales_line_key BIGINT,
    sale_id UUID,
    product_key BIGINT,
    customer_key BIGINT,
    quantity INT,
    gross_amount DECIMAL,
    delivery_address_line VARCHAR,
    delivery_region_key BIGINT,
    sale_date_key INT,
    sale_timestamp TIMESTAMP,
    PRIMARY KEY (sales_line_key)
);

CREATE TABLE fct_sales (
    sale_id UUID,
    customer_key BIGINT,
    store_key BIGINT,
    employee_key BIGINT,
    gross_amount DECIMAL,
    payment_method VARCHAR,
    channel_key TEXT,  /* no type on the canvas */
    order_date_key INT,
    shipping_date_key INT,
    delivery_date_key INT,
    PRIMARY KEY (sale_id)
);

ALTER TABLE dim_customer
    ADD FOREIGN KEY (region_key) REFERENCES dim_regions (region_key);

ALTER TABLE dim_stores
    ADD FOREIGN KEY (region_key) REFERENCES dim_regions (region_key);

ALTER TABLE dim_employees
    ADD FOREIGN KEY (store_key) REFERENCES dim_stores (store_key);

ALTER TABLE fct_sales_lines
    ADD FOREIGN KEY (product_key) REFERENCES dim_products (product_key);

ALTER TABLE fct_sales_lines
    ADD FOREIGN KEY (delivery_region_key) REFERENCES dim_regions (region_key);

ALTER TABLE fct_sales_lines
    ADD FOREIGN KEY (sale_date_key) REFERENCES dim_date (date_key);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (order_date_key) REFERENCES dim_date (date_key);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (shipping_date_key) REFERENCES dim_date (date_key);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (delivery_date_key) REFERENCES dim_date (date_key);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (channel_key) REFERENCES dim_sales_channels (channel_key);

ALTER TABLE fct_sales_lines
    ADD FOREIGN KEY (sale_id) REFERENCES fct_sales (sale_id);
