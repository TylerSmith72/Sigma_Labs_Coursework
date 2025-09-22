CREATE OR REPLACE VIEW full_airport_details AS (
	SELECT 
		a.airport_id,
		a.airport_name,
		a.airport_code,
		c.city_name,
		s.state_code
	FROM airport a
	JOIN city c
		USING(city_id)
	JOIN state s
		USING(state_id)		
);