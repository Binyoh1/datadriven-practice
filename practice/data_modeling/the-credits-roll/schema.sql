/* updates: upsert */
CREATE TABLE movies (
    movie_id UUID,
    title VARCHAR,
    runtime_minutes INT,
    release_date DATE,
    release_year INT,
    added_on TIMESTAMP,
    franchise_id UUID,
    PRIMARY KEY (movie_id)
);

CREATE TABLE personnel (
    personnel_id UUID,
    personnel_name VARCHAR,
    birth_date DATE,
    sex CHAR,
    PRIMARY KEY (personnel_id)
);

CREATE TABLE genres (
    genre_id UUID,
    genre_name VARCHAR,
    PRIMARY KEY (genre_id)
);

CREATE TABLE studios (
    studio_id UUID,
    studio_name VARCHAR,
    studio_hq_address VARCHAR,
    founding_year INT,
    PRIMARY KEY (studio_id)
);

CREATE TABLE film_casts (
    cast_id UUID,
    movie_id UUID,
    actor_id UUID,
    character_name VARCHAR,
    bill_order INT,
    PRIMARY KEY (cast_id)
);

CREATE TABLE film_credits (
    credit_id UUID,
    movie_id UUID,
    personnel_id UUID,
    job_title VARCHAR,
    PRIMARY KEY (credit_id)
);

CREATE TABLE movie_genres (
    movie_genre_id UUID,
    movie_id UUID,
    genre_id UUID,
    PRIMARY KEY (movie_genre_id)
);

CREATE TABLE movie_studios (
    movie_studio_id UUID,
    movie_id UUID,
    studio_id UUID,
    PRIMARY KEY (movie_studio_id)
);

CREATE TABLE franchises (
    franchise_id UUID,
    franchise_name VARCHAR,
    PRIMARY KEY (franchise_id)
);

ALTER TABLE film_casts
    ADD FOREIGN KEY (movie_id) REFERENCES movies (movie_id);

ALTER TABLE film_casts
    ADD FOREIGN KEY (actor_id) REFERENCES personnel (personnel_id);

ALTER TABLE film_credits
    ADD FOREIGN KEY (personnel_id) REFERENCES personnel (personnel_id);

ALTER TABLE movie_genres
    ADD FOREIGN KEY (genre_id) REFERENCES genres (genre_id);

ALTER TABLE movie_genres
    ADD FOREIGN KEY (movie_id) REFERENCES movies (movie_id);

ALTER TABLE movie_studios
    ADD FOREIGN KEY (studio_id) REFERENCES studios (studio_id);

ALTER TABLE movie_studios
    ADD FOREIGN KEY (movie_id) REFERENCES movies (movie_id);

ALTER TABLE movies
    ADD FOREIGN KEY (franchise_id) REFERENCES franchises (franchise_id);
