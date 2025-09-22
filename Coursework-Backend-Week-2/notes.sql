-- DROP TABLE pokemon;
-- DROP TABLE pokemon_type;
-- DROP TABLE type_assignment;


-- CREATE TABLE pokemon (
--     pokemon_id INT GENERATED ALWAYS AS IDENTITY,
--     pokemon_name VARCHAR(30) UNIQUE NOT NULL,
--     pokemon_height SMALLINT NOT NULL,
--     pokemon_weight INT NOT NULL,
--     pokemon_description TEXT NOT NULL,
--     PRIMARY KEY (pokemon_id)
-- );

-- CREATE TABLE pokemon_type (
--     type_id INT GENERATED ALWAYS AS IDENTITY,
--     type_name VARCHAR(30) UNIQUE NOT NULL,
--     PRIMARY KEY (type_id)
-- );

-- CREATE TABLE type_assignment (
--     assignment_id INT GENERATED ALWAYS AS IDENTITY,
--     type_id INT REFERENCES pokemon_type(type_id),
--     pokemon_id INT REFERENCES pokemon(pokemon_id),
--     PRIMARY KEY (assignment_id)
-- );


-- SELECT pokemon_name, type_name, pokemon_type.type_id 
-- FROM pokemon, pokemon_type, type_assignment 
-- WHERE pokemon.pokemon_id = type_assignment.pokemon_id 
-- and pokemon_type.type_id = type_assignment.type_id;




-- SELECT PT.type_name, AVG(P.pokemon_weight)
-- FROM pokemon_type AS PT
-- JOIN type_assignment AS TA
--     USING(type_id)
-- JOIN pokemon AS P
--     USING(pokemon_id)
-- GROUP BY PT.type_name;







with joined_pokemon_cte as (
	select *
	FROM pokemon as p
	JOIN type_assignment as ta ON ta.pokemon_id = p.pokemon_id
	JOIN pokemon_type as t ON ta.type_id = t.type_id
),
pokemon_count_types AS (
    SELECT P.pokemon_id, P.pokemon_name, COUNT(PT.type_name) type_count
    FROM pokemon AS P
    JOIN type_assignment AS TA 
        USING(pokemon_id)
    JOIN pokemon_type AS PT 
        USING(type_id)
    GROUP BY P.pokemon_id
)
SELECT JT.pokemon_id, JT.pokemon_name, JT.type_name
FROM joined_pokemon_cte AS JT
JOIN pokemon_count_types AS PCT
    USING(pokemon_id)
GROUP BY JT.pokemon_id
HAVING COUNT(PCT.type_count) > 1;



-- Get description length
-- get primary types

select PT.type_name, 
ROUND(AVG(LENGTH(P.pokemon_description)), 2) AS avg_desc
FROM pokemon_type AS PT
JOIN type_assignment AS TA
    USING (type_id)
JOIN pokemon AS P
    USING(pokemon_id)
GROUP BY PT.type_name
ORDER BY avg_desc DESC
LIMIT 1