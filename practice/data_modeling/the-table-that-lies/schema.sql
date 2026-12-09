CREATE TABLE session_lines (
    session_line_id UUID,
    session_id UUID,
    service_id UUID,
    quantity INT,
    line_amount DECIMAL,
    PRIMARY KEY (session_line_id)
);

CREATE TABLE sessions (
    session_id UUID,
    client_id UUID,
    store_id UUID,
    stylist_id UUID,
    session_amount DECIMAL,
    session_start_timestamp TIMESTAMP,
    session_end_timestamp TIMESTAMP,
    PRIMARY KEY (session_id)
);

CREATE TABLE sales_lines (
    sale_line_id UUID,
    sale_id UUID,
    product_id UUID,
    quantity INT,
    line_amount DECIMAL,
    PRIMARY KEY (sale_line_id)
);

CREATE TABLE sales (
    sale_id UUID,
    client_id UUID,
    store_id UUID,
    stylist_id UUID,
    sale_amount DECIMAL,
    sale_timestamp TIMESTAMP,
    PRIMARY KEY (sale_id)
);

CREATE TABLE clients (
    client_id UUID,
    client_name VARCHAR,
    client_email VARCHAR,
    client_phone VARCHAR,
    PRIMARY KEY (client_id)
);

CREATE TABLE stores (
    store_id UUID,
    store_address VARCHAR,
    city VARCHAR,
    state VARCHAR,
    country VARCHAR,
    opened_at TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (store_id)
);

CREATE TABLE stylists (
    stylist_id UUID,
    stylist_name VARCHAR,
    store_id UUID,
    manager_id UUID,
    salary DECIMAL,
    joined_at TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (stylist_id)
);

CREATE TABLE products (
    product_id UUID,
    sku VARCHAR,
    product_name VARCHAR,
    product_category VARCHAR,
    unit_price DECIMAL,
    unit_cost DECIMAL,
    added_at TIMESTAMP,
    PRIMARY KEY (product_id),
    UNIQUE (sku)
);

CREATE TABLE services (
    service_id UUID,
    service_name VARCHAR,
    service_category VARCHAR,
    unit_price DECIMAL,
    added_at TIMESTAMP,
    PRIMARY KEY (service_id)
);

ALTER TABLE session_lines
    ADD FOREIGN KEY (session_id) REFERENCES sessions (session_id);

ALTER TABLE sales_lines
    ADD FOREIGN KEY (sale_id) REFERENCES sales (sale_id);

ALTER TABLE sessions
    ADD FOREIGN KEY (client_id) REFERENCES clients (client_id);

ALTER TABLE sales
    ADD FOREIGN KEY (client_id) REFERENCES clients (client_id);

ALTER TABLE sales
    ADD FOREIGN KEY (store_id) REFERENCES stores (store_id);

ALTER TABLE sessions
    ADD FOREIGN KEY (store_id) REFERENCES stores (store_id);

ALTER TABLE stylists
    ADD FOREIGN KEY (store_id) REFERENCES stores (store_id);

ALTER TABLE sessions
    ADD FOREIGN KEY (stylist_id) REFERENCES stylists (stylist_id);

ALTER TABLE sales
    ADD FOREIGN KEY (stylist_id) REFERENCES stylists (stylist_id);

ALTER TABLE sales_lines
    ADD FOREIGN KEY (product_id) REFERENCES products (product_id);

ALTER TABLE session_lines
    ADD FOREIGN KEY (service_id) REFERENCES services (service_id);
