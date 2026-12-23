CREATE TABLE fct_sales (
    sales_line_id UUID,
    sale_id UUID,
    listing_version_id UUID,
    seller_id UUID,
    sold_at TIMESTAMP,
    units_sold INT,
    amount DECIMAL
);

CREATE TABLE dim_sellers (
    seller_id UUID,
    seller_name VARCHAR,
    registered_on TIMESTAMP,
    PRIMARY KEY (seller_id)
);

CREATE TABLE dim_listings (
    listing_version_id UUID,
    listing_id UUID,
    seller_id UUID,
    product_id UUID,
    product_name VARCHAR,
    unit_price DECIMAL,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    is_active BOOLEAN,
    PRIMARY KEY (listing_version_id)
);

ALTER TABLE dim_listings
    ADD FOREIGN KEY (seller_id) REFERENCES dim_sellers (seller_id);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (seller_id) REFERENCES dim_sellers (seller_id);

ALTER TABLE fct_sales
    ADD FOREIGN KEY (listing_version_id) REFERENCES dim_listings (listing_version_id);
