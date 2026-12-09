CREATE TABLE fct_order_lines (
    order_line_key BIGINT,
    order_id UUID,
    product_key BIGINT,
    quantity INT,
    line_revenue DECIMAL,
    line_discount DECIMAL,
    truck_key BIGINT,
    customer_key BIGINT,
    operating_location_key BIGINT,
    order_timestamp TIMESTAMP,
    PRIMARY KEY (order_line_key)
);

CREATE TABLE fct_orders (
    order_id UUID,
    customer_key BIGINT,
    payment_method VARCHAR,
    order_revenue DECIMAL,
    order_discount DECIMAL,
    truck_key BIGINT,
    operating_location_key BIGINT,
    order_timestamp TEXT,  /* no type on the canvas */
    PRIMARY KEY (order_id)
);

CREATE TABLE dim_customers (
    customer_key BIGINT,
    customer_id UUID,
    customer_name VARCHAR,
    customer_sex CHAR,
    PRIMARY KEY (customer_key),
    UNIQUE (customer_id)
);

CREATE TABLE dim_menus (
    menu_key BIGINT,
    menu_id UUID,
    menu_type VARCHAR,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (menu_key)
);

CREATE TABLE dim_operating_locations (
    operating_location_key BIGINT,
    location_name VARCHAR,
    gps_latitude DECIMAL,
    gps_longitude DECIMAL,
    city VARCHAR,
    state VARCHAR,
    country VARCHAR,
    is_active BOOLEAN,
    PRIMARY KEY (operating_location_key)
);

CREATE TABLE dim_trucks (
    truck_key BIGINT,
    truck_id UUID,
    plate_number VARCHAR,
    menu_key BIGINT,
    mpg FLOAT,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (truck_key),
    UNIQUE (truck_id)
);

CREATE TABLE dim_truck_operators (
    operator_key BIGINT,
    operator_id UUID,
    operator_name VARCHAR,
    salary DECIMAL,
    truck_key BIGINT,
    registered_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (operator_key)
);

CREATE TABLE dim_products (
    product_key BIGINT,
    product_id UUID,
    category VARCHAR,
    added_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (product_key)
);

CREATE TABLE bridge_menu_listings (
    menu_listing_key BIGINT,
    menu_key BIGINT,
    product_key BIGINT,
    selling_price DECIMAL,
    unit_cost DECIMAL,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (menu_listing_key)
);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (operating_location_key) REFERENCES dim_operating_locations (operating_location_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (operating_location_key) REFERENCES dim_operating_locations (operating_location_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (truck_key) REFERENCES dim_trucks (truck_key);

ALTER TABLE fct_orders
    ADD FOREIGN KEY (truck_key) REFERENCES dim_trucks (truck_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (order_id) REFERENCES fct_orders (order_id);

ALTER TABLE dim_truck_operators
    ADD FOREIGN KEY (truck_key) REFERENCES dim_trucks (truck_key);

ALTER TABLE fct_order_lines
    ADD FOREIGN KEY (product_key) REFERENCES dim_products (product_key);

ALTER TABLE bridge_menu_listings
    ADD FOREIGN KEY (product_key) REFERENCES dim_products (product_key);

ALTER TABLE bridge_menu_listings
    ADD FOREIGN KEY (menu_key) REFERENCES dim_menus (menu_key);

ALTER TABLE dim_trucks
    ADD FOREIGN KEY (menu_key) REFERENCES dim_menus (menu_key);
