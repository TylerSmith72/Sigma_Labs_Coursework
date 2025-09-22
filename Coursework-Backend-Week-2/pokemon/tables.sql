-- All of the SQL commands to create the database, tables and relationships for the Pokemon DatabaseDROP TABLE pokemon;

DROP TABLE type_assignment;
DROP TABLE pokemon;
DROP TABLE pokemon_type;


CREATE TABLE pokemon (
    pokemon_id INT GENERATED ALWAYS AS IDENTITY,
    pokemon_name VARCHAR(30) UNIQUE NOT NULL,
    pokemon_height SMALLINT NOT NULL,
    pokemon_weight INT NOT NULL,
    pokemon_description TEXT NOT NULL,
    PRIMARY KEY (pokemon_id)
);

CREATE TABLE pokemon_type (
    type_id INT GENERATED ALWAYS AS IDENTITY,
    type_name VARCHAR(30) UNIQUE NOT NULL,
    PRIMARY KEY (type_id)
);

CREATE TABLE type_assignment (
    assignment_id INT GENERATED ALWAYS AS IDENTITY,
    type_id INT REFERENCES pokemon_type(type_id),
    pokemon_id INT REFERENCES pokemon(pokemon_id),
    PRIMARY KEY (assignment_id)
);