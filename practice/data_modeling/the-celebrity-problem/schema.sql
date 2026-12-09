CREATE TABLE fct_comment_events (
    event_key BIGINT,
    event_id UUID,
    comment_id UUID,
    post_id UUID,
    post_key BIGINT,
    actor_user_id UUID,
    actor_user_key BIGINT,
    content TEXT,
    event_timestamp TIMESTAMP,
    ingested_at TIMESTAMP,
    PRIMARY KEY (event_key),
    UNIQUE (event_id)
);

CREATE TABLE dim_users (
    user_key BIGINT,
    user_id UUID,
    username VARCHAR,
    status VARCHAR,
    state VARCHAR,
    country VARCHAR,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (user_key)
);

CREATE TABLE fct_engagement_events (
    event_key BIGINT,
    event_id UUID,
    post_id UUID,
    post_key BIGINT,
    actor_user_id UUID,
    engagement_type_key INT,
    actor_user_key BIGINT,
    event_timestamp TIMESTAMP,
    ingested_at TIMESTAMP,
    PRIMARY KEY (event_key),
    UNIQUE (event_id)
);

CREATE TABLE fct_follow_events (
    event_key BIGINT,
    event_id UUID,
    follower_id UUID,
    followee_id UUID,
    action_type VARCHAR,
    event_timestamp TIMESTAMP,
    ingested_at TIMESTAMP,
    PRIMARY KEY (event_key)
);

CREATE TABLE dim_users_current (
    user_id UUID,
    username VARCHAR,
    PRIMARY KEY (user_id)
);

CREATE TABLE dim_posts (
    post_key BIGINT,
    post_id UUID,
    author_user_id UUID,
    content TEXT,
    visibility VARCHAR,
    posted_at TIMESTAMP,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    is_current BOOLEAN,
    PRIMARY KEY (post_key)
);

CREATE TABLE dim_engagement_types (
    engagement_type_key INT,
    engagement_type VARCHAR,
    category VARCHAR,
    PRIMARY KEY (engagement_type_key)
);

ALTER TABLE fct_comment_events
    ADD FOREIGN KEY (actor_user_key) REFERENCES dim_users (user_key);

ALTER TABLE fct_engagement_events
    ADD FOREIGN KEY (actor_user_key) REFERENCES dim_users (user_key);

ALTER TABLE dim_users
    ADD FOREIGN KEY (user_id) REFERENCES dim_users_current (user_id);

ALTER TABLE fct_follow_events
    ADD FOREIGN KEY (followee_id) REFERENCES dim_users_current (user_id);

ALTER TABLE fct_follow_events
    ADD FOREIGN KEY (follower_id) REFERENCES dim_users_current (user_id);

ALTER TABLE dim_posts
    ADD FOREIGN KEY (author_user_id) REFERENCES dim_users_current (user_id);

ALTER TABLE fct_engagement_events
    ADD FOREIGN KEY (post_key) REFERENCES dim_posts (post_key);

ALTER TABLE fct_engagement_events
    ADD FOREIGN KEY (engagement_type_key) REFERENCES dim_engagement_types (engagement_type_key);
