-- Queries related to your pokemon database
SELECT * FROM pokemon LIMIT 5;

SELECT pokemon_name, pokemon_height FROM pokemon LIMIT 5;

SELECT * FROM pokemon_type LIMIT 5;
SELECT * FROM type_assignment LIMIT 5;

SELECT pokemon_name, pokemon_height FROM pokemon ORDER BY pokemon_height ASC LIMIT 1;
SELECT pokemon_name, pokemon_height FROM pokemon ORDER BY pokemon_height DESC LIMIT 1;
SELECT pokemon_name, pokemon_weight FROM pokemon ORDER BY pokemon_weight DESC LIMIT 5;

SELECT pokemon_name, pokemon_height, pokemon_weight FROM pokemon WHERE pokemon_height > 100 AND pokemon_weight < 10000;
SELECT pokemon_name, pokemon_height FROM pokemon WHERE pokemon_height = 100 OR pokemon_height = 200 LIMIT 5;
SELECT pokemon_name, pokemon_weight FROM pokemon WHERE pokemon_weight BETWEEN 10 AND 500 LIMIT 5;

SELECT pokemon_name, pokemon_height 
FROM pokemon 
WHERE pokemon_name ILIKE 'machop' 
    OR pokemon_name ILIKE 'machoke' 
    OR pokemon_name ILIKE 'machamp';

SELECT pokemon_name
FROM pokemon
WHERE pokemon_name
    ILIKE 'cha%';

SELECT pokemon_name
FROM pokemon
WHERE pokemon_name
    ILIKE '%saur';

SELECT T.type_name
FROM type_assignment
JOIN pokemon_type T
    USING(type_id)
LIMIT 5;

SELECT P.pokemon_name, T.type_name
FROM type_assignment AS TA
JOIN pokemon AS P
    USING(pokemon_id)
JOIN pokemon_type AS T
    USING(type_id)
LIMIT 5;


SELECT pokemon_name 
FROM pokemon AS P
JOIN type_assignment AS TA
    USING(pokemon_id)
JOIN pokemon_type AS PT
    USING(type_id)
WHERE PT.type_name = 'Fire'
LIMIT 5;

SELECT P.pokemon_name, P.pokemon_weight
FROM pokemon AS P
JOIN type_assignment AS TA
    USING(pokemon_id)
JOIN pokemon_type AS PT
    USING(type_id)
WHERE PT.type_name = 'Ghost'
ORDER BY P.pokemon_weight DESC
LIMIT 1;

SELECT P.pokemon_name, PT.type_name, P.pokemon_weight
FROM pokemon AS P
JOIN type_assignment AS TA
    USING(pokemon_id)
JOIN pokemon_type AS PT
    USING(type_id)
ORDER BY P.pokemon_weight DESC
LIMIT 5;

SELECT P.pokemon_name, P.pokemon_description
FROM pokemon AS P
JOIN type_assignment AS TA
    USING(pokemon_id)
JOIN pokemon_type AS PT
    USING(type_id)
WHERE PT.type_name = 'Fighting'
AND P.pokemon_description ILIKE '%punch%'
LIMIT 5;