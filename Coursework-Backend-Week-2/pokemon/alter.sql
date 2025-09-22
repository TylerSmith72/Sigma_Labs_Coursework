-- Any custom update statements for the pokemon table

UPDATE pokemon SET pokemon_weight = 50 WHERE pokemon_id = 1;

DELETE FROM pokemon_type WHERE type_name = 'Fighting';

UPDATE type_assignment SET type_id = 5 WHERE pokemon_id = 1 and type_id = 2;