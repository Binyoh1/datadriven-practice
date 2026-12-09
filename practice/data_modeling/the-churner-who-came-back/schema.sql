CREATE TABLE dim_subscribers (
    subscriber_key BIGINT,
    subbscriber_id UUID,
    subscriber_name VARCHAR,
    email VARCHAR,
    registered_at TIMESTAMP,
    account_status VARCHAR,
    PRIMARY KEY (subscriber_key),
    UNIQUE (subbscriber_id)
);

CREATE TABLE dim_subscription_tiers (
    tier_key INT,
    tier_id UUID,
    tier_name VARCHAR,
    tier_description TEXT,
    created_at TIMESTAMP,
    PRIMARY KEY (tier_key),
    UNIQUE (tier_id)
);

CREATE TABLE dim_subscription_plans (
    plan_key INT,
    plan_id UUID,
    tier_key INT,
    plan_name VARCHAR,
    plan_type VARCHAR,
    billing_period VARCHAR,
    max_headcount INT,
    created_at TIMESTAMP,
    PRIMARY KEY (plan_key),
    UNIQUE (plan_id)
);

CREATE TABLE dim_regions (
    region_key BIGINT,
    city VARCHAR,
    state_province VARCHAR,
    country_code CHAR,
    country VARCHAR,
    reporting_region VARCHAR,
    PRIMARY KEY (region_key)
);

CREATE TABLE dim_subscriptions (
    subscription_key BIGINT,
    subscription_id UUID,
    subscriber_key BIGINT,
    original_plan_key INT,
    prev_subscription_key BIGINT,
    started_at TIMESTAMP,
    ended_at TIMESTAMP,
    subscription_status VARCHAR,
    created_at TIMESTAMP,
    PRIMARY KEY (subscription_key),
    UNIQUE (subscription_id)
);

CREATE TABLE fct_subscription_events (
    event_key BIGINT,
    event_id UUID,
    subscription_key BIGINT,
    event_type VARCHAR,
    prev_plan_key INT,
    new_plan_key INT,
    recorded_at TIMESTAMP,
    effective_at TIMESTAMP,
    PRIMARY KEY (event_key),
    UNIQUE (event_id)
);

CREATE TABLE fct_monthly_snapshots (
    snapshot_key BIGINT,
    snapshot_date DATE,
    subscription_key BIGINT,
    plan_key INT,
    region_key BIGINT,
    subscription_status VARCHAR,
    mrr_amount DECIMAL,
    currency_code CHAR,
    PRIMARY KEY (snapshot_key)
);

CREATE TABLE dim_plan_prices (
    price_key INT,
    plan_key INT,
    region_key BIGINT,
    amount DECIMAL,
    billing_period VARCHAR,
    effective_from TIMESTAMP,
    effective_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (price_key)
);

ALTER TABLE dim_subscription_plans
    ADD FOREIGN KEY (tier_key) REFERENCES dim_subscription_tiers (tier_key);

ALTER TABLE dim_subscriptions
    ADD FOREIGN KEY (subscriber_key) REFERENCES dim_subscribers (subscriber_key);

ALTER TABLE dim_subscriptions
    ADD FOREIGN KEY (original_plan_key) REFERENCES dim_subscription_plans (plan_key);

ALTER TABLE fct_subscription_events
    ADD FOREIGN KEY (subscription_key) REFERENCES dim_subscriptions (subscription_key);

ALTER TABLE fct_subscription_events
    ADD FOREIGN KEY (prev_plan_key) REFERENCES dim_subscription_plans (plan_key);

ALTER TABLE fct_subscription_events
    ADD FOREIGN KEY (new_plan_key) REFERENCES dim_subscription_plans (plan_key);

ALTER TABLE fct_monthly_snapshots
    ADD FOREIGN KEY (subscription_key) REFERENCES dim_subscriptions (subscription_key);

ALTER TABLE fct_monthly_snapshots
    ADD FOREIGN KEY (plan_key) REFERENCES dim_subscription_plans (plan_key);

ALTER TABLE fct_monthly_snapshots
    ADD FOREIGN KEY (region_key) REFERENCES dim_regions (region_key);

ALTER TABLE dim_plan_prices
    ADD FOREIGN KEY (plan_key) REFERENCES dim_subscription_plans (plan_key);

ALTER TABLE dim_plan_prices
    ADD FOREIGN KEY (region_key) REFERENCES dim_regions (region_key);
