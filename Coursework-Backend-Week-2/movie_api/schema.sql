-- This file contains all of the SQL commands to create the database, tables and relationships for the Movies Database

DROP TABLE movie_genres;
DROP TABLE movie;
DROP TABLE genre;
DROP TABLE language;
DROP TABLE country;

CREATE TABLE language (
    id INT4 GENERATED ALWAYS AS IDENTITY,
    language_name varchar,
    PRIMARY KEY (id)
);

CREATE TABLE country (
    id INT4 GENERATED ALWAYS AS IDENTITY,
    country_name VARCHAR,
    PRIMARY KEY (id)
);

CREATE TABLE movie (
    id INT4 GENERATED ALWAYS AS IDENTITY,
    title VARCHAR NOT NULL,
    release_date DATE,
    score FLOAT8,
    overview VARCHAR,
    orig_title VARCHAR,
    movie_status VARCHAR,
    language_id INT4 REFERENCES language(id),
    budget FLOAT8,
    revenue FLOAT8,
    country_id INT4 REFERENCES country(id),
    PRIMARY KEY (id)
);

CREATE TABLE genre (
    id INT4 GENERATED ALWAYS AS IDENTITY,
    genre_name VARCHAR,
    PRIMARY KEY (id)
);

CREATE TABLE movie_genres (
    id INT8 GENERATED ALWAYS AS IDENTITY,
    movie_id INT8 REFERENCES movie(id),
    genre_id INT4 REFERENCES genre(id),
    PRIMARY KEY (id)
);


