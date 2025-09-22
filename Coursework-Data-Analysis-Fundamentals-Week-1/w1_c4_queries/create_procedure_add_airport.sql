CREATE OR REPLACE PROCEDURE add_airport(
	IN airportname VARCHAR, 
	IN code VARCHAR, 
	IN cityname VARCHAR, 
	IN state VARCHAR
)
LANGUAGE plpgsql
AS $$
	DECLARE
		new_city_id INT;
		new_airport_id INT;
	BEGIN
		SELECT c.city_id INTO new_city_id
		FROM city AS c
		WHERE c.city_name ILIKE cityname;

		SELECT MAX(airport_id) + 1 INTO new_airport_id
		FROM airport;

		INSERT INTO airport
			(airport_id, airport_name, airport_code, city_id)
		VALUES (
			new_airport_id, airportname, code, new_city_id
		);
	END;
$$;