-- Any custom INSERT statements for the pokemon table

-- Inserting Pokemon: --

INSERT INTO pokemon
(pokemon_name, pokemon_height, pokemon_weight, pokemon_description) 
VALUES('Kabuto', 500, 11500, 'It is thought to have inhabited beaches 300 million years ago.')
;


-- Inserting Types: --

INSERT INTO pokemon_type
(type_name)
VALUES('rock');
INSERT INTO pokemon_type
(type_name)
VALUES('bug');
INSERT INTO pokemon_type
(type_name)
VALUES('Fighting'),
('Psychic'),
('Water'),
('Poison')
;


-- Inserting Pokemon Type Links:

INSERT INTO type_assignment
(type_id, pokemon_id)
VALUES(1,1);
INSERT INTO type_assignment
(type_id, pokemon_id)
VALUES(2,1);