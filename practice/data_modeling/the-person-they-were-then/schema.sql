CREATE TABLE fct_ad_impressions (
    impression_key UUID,
    impression_id UUID,
    user_key UUID,
    channel_key UUID,
    device_location_key UUID,
    date_key INT,
    impression_timestamp TIMESTAMP,
    revenue_amount DECIMAL,
    currency_code CHAR,
    click_indicator BOOLEAN,
    PRIMARY KEY (impression_key),
    UNIQUE (impression_id)
);

CREATE TABLE dim_channels (
    channel_key UUID,
    channel_name VARCHAR,
    channel_type VARCHAR,
    PRIMARY KEY (channel_key)
);

/* updates: append */
CREATE TABLE dim_users (
    user_key UUID,
    user_id UUID,
    username VARCHAR,
    subscription_tier_key UUID,
    registered_location_key UUID,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (user_key),
    UNIQUE (user_id)
);

CREATE TABLE dim_locations (
    location_key UUID,
    city VARCHAR,
    state_or_province VARCHAR,
    country VARCHAR,
    PRIMARY KEY (location_key)
);

CREATE TABLE dim_subscription_tiers (
    subsciption_tier_key UUID,
    tier_name VARCHAR,
    monthly_pricing DECIMAL,
    PRIMARY KEY (subsciption_tier_key)
);

CREATE TABLE dim_date (
    date_key INT,
    calendar_date DATE,
    month_num INT,
    calendar_month VARCHAR,
    quarter_num INT,
    calendar_year INT,
    PRIMARY KEY (date_key)
);

ALTER TABLE fct_ad_impressions
    ADD FOREIGN KEY (channel_key) REFERENCES dim_channels (channel_key);

ALTER TABLE fct_ad_impressions
    ADD FOREIGN KEY (user_key) REFERENCES dim_users (user_key);

ALTER TABLE fct_ad_impressions
    ADD FOREIGN KEY (device_location_key) REFERENCES dim_locations (location_key);

ALTER TABLE dim_users
    ADD FOREIGN KEY (registered_location_key) REFERENCES dim_locations (location_key);

ALTER TABLE dim_users
    ADD FOREIGN KEY (subscription_tier_key) REFERENCES dim_subscription_tiers (subsciption_tier_key);

ALTER TABLE fct_ad_impressions
    ADD FOREIGN KEY (date_key) REFERENCES dim_date (date_key);
