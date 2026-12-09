CREATE TABLE fct_workout_sets (
    set_key BIGINT,
    session_key BIGINT,
    user_key BIGINT,
    exercise_key INT,
    set_number INT,
    status VARCHAR,
    session_date_key INT,
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    PRIMARY KEY (set_key)
);

CREATE TABLE fct_set_measurements (
    set_measurement_key BIGINT,
    set_key BIGINT,
    metric_type VARCHAR,
    metric_value DECIMAL,
    metric_unit VARCHAR,
    PRIMARY KEY (set_measurement_key)
);

CREATE TABLE dim_users (
    user_key BIGINT,
    user_id UUID,
    user_name VARCHAR,
    email VARCHAR,
    address VARCHAR,
    region_key BIGINT,
    registered_on TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_active BOOLEAN,
    PRIMARY KEY (user_key)
);

CREATE TABLE dim_exercises (
    exercise_key INT,
    exercise_id UUID,
    exercise_name VARCHAR,
    category VARCHAR,
    classification VARCHAR,
    added_on TIMESTAMP,
    PRIMARY KEY (exercise_key)
);

CREATE TABLE dim_date (
    date_key INT,
    date DATE,
    day_of_week VARCHAR,
    weekday_num INT,
    month_num INT,
    month VARCHAR,
    week_num INT,
    year INT,
    PRIMARY KEY (date_key)
);

CREATE TABLE dim_regions (
    region_key BIGINT,
    city VARCHAR,
    state_code CHAR,
    satte VARCHAR,
    country_code CHAR,
    country VARCHAR,
    PRIMARY KEY (region_key)
);

ALTER TABLE fct_set_measurements
    ADD FOREIGN KEY (set_key) REFERENCES fct_workout_sets (set_key);

ALTER TABLE fct_workout_sets
    ADD FOREIGN KEY (user_key) REFERENCES dim_users (user_key);

ALTER TABLE fct_workout_sets
    ADD FOREIGN KEY (exercise_key) REFERENCES dim_exercises (exercise_key);

ALTER TABLE fct_workout_sets
    ADD FOREIGN KEY (session_date_key) REFERENCES dim_date (date_key);

ALTER TABLE dim_users
    ADD FOREIGN KEY (region_key) REFERENCES dim_regions (region_key);
