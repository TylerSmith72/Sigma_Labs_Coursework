CREATE OR REPLACE PROCEDURE get_laser_colours_for_state(
	IN input_state_name VARCHAR,
	INOUT result_out refcursor
)
LANGUAGE plpgsql
AS $$
	BEGIN
		OPEN result_out FOR (
			WITH target_state AS (
				SELECT state_id
				FROM state
				WHERE state_name ILIKE ('%' || input_state_name || '%')
			),
			cities_in_state AS (
				SELECT city_id
				FROM city
				WHERE state_id IN (SELECT state_id FROM target_state)
			),
			airports_in_state AS (
				SELECT airport_id
				FROM airport
				WHERE city_id IN (SELECT city_id FROM cities_in_state)
			),
			incidents_in_state AS (
				SELECT laser_colour
				FROM laser_incident
				WHERE airport_id IN (SELECT airport_id FROM airports_in_state)
			),
			simplified_colors AS (
				SELECT get_simple_laser_colour(laser_colour) AS simple_color
				FROM incidents_in_state
			)
			SELECT
				simple_color,
				COUNT(*) AS incident_count
			FROM simplified_colors
			GROUP BY simple_color
			ORDER BY incident_count DESC
		);
	END;
$$;

BEGIN;
	CALL get_laser_colours_for_state('Texas', 'mycursor');
	FETCH FORWARD 1000 FROM mycursor;
COMMIT;