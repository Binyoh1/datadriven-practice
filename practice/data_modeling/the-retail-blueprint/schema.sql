CREATE TABLE fct_sales (
    sales_line_key UUID,
    sale_id UUID,
    customer_key UUID,
    product_key UUID,
    sales_channel_key UUID,
    sale_date_key INT,
    sale_time TIMESTAMP,
    units_sold INT,
    gross_sales_amount DECIMAL,
    PRIMARY KEY (sales_line_key)
);

CREATE TABLE dim_customers (
    customer_key UUID,
    customer_id UUID,
    customer_name VARCHAR,
    birth_date DATE,
    sex CHAR,
    customer_segment VARCHAR,
    geography_key UUID,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (customer_key),
    UNIQUE (customer_id)
);

CREATE TABLE dim_geography (
    geography_key UUID,
    address_line VARCHAR,
    postal_code VARCHAR,
    city VARCHAR,
    state_or_province VARCHAR,
    country TEXT,  /* no type on the canvas */
    PRIMARY KEY (geography_key)
);

CREATE TABLE dim_products (
    product_key UUID,
    sku UUID,
    unit_price DECIMAL,
    cost_price DECIMAL,
    category VARCHAR,
    sub_category VARCHAR,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (product_key),
    UNIQUE (sku)
);

CREATE TABLE sales_channels (
    sales_channel_key UUID,
    channel_name VARCHAR,
    channel_type VARCHAR,
    PRIMARY KEY (sales_channel_key)
);

CREATE TABLE dime_date (
    date_key INT,
    calendar_date DATE,
    day_of_month INT,
    day_of_week INT,
    month_number INT,
    month_name VARCHAR,
    quarter_number INT,
    calendar_year INT,
    year_month CHAR,
    PRIMARY KEY (date_key)
);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);

ALTER TABLE dim_customers
    ADD FOREIGN KEY (geography_key) REFERENCES dim_geography (geography_key);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (sales_channel_key) REFERENCES sales_channels (sales_channel_key);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (sale_date_key) REFERENCES dime_date (date_key);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (product_key) REFERENCES dim_products (product_key);
