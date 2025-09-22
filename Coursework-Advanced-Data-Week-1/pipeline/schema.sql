DROP TABLE request_interaction;
DROP TABLE rating_interaction;
DROP TABLE exhibition;
DROP TABLE floor;
DROP TABLE department;
DROP TABLE request;
DROP TABLE rating;



CREATE TABLE department (
    department_id SMALLINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL
);

CREATE TABLE floor (
    floor_id SMALLINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    floor_name VARCHAR(100) NOT NULL
);

CREATE TABLE exhibition (
    exhibition_id SMALLINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    exhibition_name VARCHAR(100) NOT NULL,
    department_id SMALLINT REFERENCES department(department_id) NOT NULL,
    floor_id SMALLINT REFERENCES floor(floor_id) NOT NULL,
    exhibition_start_date DATE NOT NULL,
    public_id text
);

CREATE TABLE request (
    request_id SMALLINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    request_value SMALLINT NOT NULL, 
    request_description VARCHAR(100)
);

CREATE TABLE request_interaction (
    request_interaction_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    exhibition_id SMALLINT REFERENCES exhibition(exhibition_id) NOT NULL,
    request_id SMALLINT REFERENCES request(request_id) NOT NULL,
    event_at TIMESTAMPTZ NOT NULL
);

CREATE TABLE rating (
    rating_id SMALLINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    rating_value SMALLINT NOT NULL,
    rating_description VARCHAR(100)
);

CREATE TABLE rating_interaction (
    rating_interaction_id SMALLINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    exhibition_id SMALLINT REFERENCES exhibition(exhibition_id) NOT NULL,
    rating_id SMALLINT REFERENCES rating(rating_id) NOT NULL,
    event_at TIMESTAMPTZ NOT NULL
);

-- Floors
INSERT INTO floor (
    floor_name
)
VALUES (
    'Vault'
);

INSERT INTO floor (
    floor_name
)
VALUES (
    '1'
);

INSERT INTO floor (
    floor_name
)
VALUES (
    '2'
);

INSERT INTO floor (
    floor_name
)
VALUES (
    '3'
);

-- Departments
INSERT INTO department (
    department_name
)
VALUES (
    'Geology'
);

INSERT INTO department (
    department_name
)
VALUES (
    'Entomology'
);

INSERT INTO department (
    department_name
)
VALUES (
    'Zoology'
);

INSERT INTO department (
    department_name
)
VALUES (
    'Ecology'
);

INSERT INTO department (
    department_name
)
VALUES (
    'Paleontology'
);

SET datestyle = dmy;

-- Exhibitions
INSERT INTO exhibition (
    exhibition_name,
    department_id,
    floor_id,
    exhibition_start_date,
    public_id
)
VALUES (
    'Measureless to Man',
    1,
    2,
    '23/08/2021',
    'EXH_00'
);

INSERT INTO exhibition (
    exhibition_name,
    department_id,
    floor_id,
    exhibition_start_date,
    public_id
)
VALUES (
    'Adaptation',
    2,
    1,
    '01/07/2019',
    'EXH_01'
);

INSERT INTO exhibition (
    exhibition_name,
    department_id,
    floor_id,
    exhibition_start_date,
    public_id
)
VALUES (
    'The Crenshaw Collection',
    3,
    3,
    '03/03/2021',
    'EXH_02'
);

INSERT INTO exhibition (
    exhibition_name,
    department_id,
    floor_id,
    exhibition_start_date,
    public_id
)
VALUES (
    'Cetacean Sensations',
    3,
    2,
    '01/07/2019',
    'EXH_03'
);

INSERT INTO exhibition (
    exhibition_name,
    department_id,
    floor_id,
    exhibition_start_date,
    public_id
)
VALUES (
    'Our Polluted World',
    4,
    4,
    '12/05/2021',
    'EXH_04'
);

INSERT INTO exhibition (
    exhibition_name,
    department_id,
    floor_id,
    exhibition_start_date,
    public_id
)
VALUES (
    'Thunder Lizards',
    5,
    2,
    '01/02/2023',
    'EXH_05'
);
