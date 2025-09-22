CREATE OR REPLACE VIEW airport_details AS (
	SELECT a.* , c.city_name, s.state_name
	FROM airport a
	JOIN city c
		USING(city_id)
	JOIN state s
		USING(state_id)
)

SELECT * FROM airport_details;