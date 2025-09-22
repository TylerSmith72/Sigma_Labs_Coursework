WITH city_airport_count AS (
	SELECT city_id, count(*) AS airport_count
	FROM airport
	GROUP BY city_id
),
cities_with_airport_count AS (
	SELECT 
		c.city_id,
		c.city_name,
		c.state_id,
		COALESCE(cac.airport_count, 0) AS airport_count
	FROM city c
	LEFT JOIN city_airport_count AS cac
		USING(city_id)
),
state_avg_airports AS (
	SELECT
		s.state_name,
		AVG(cwa.airport_count) AS avg_airports_per_city
	FROM state s
	JOIN cities_with_airport_count AS cwa
		USING(state_id)
	GROUP BY s.state_name
)
SELECT * 
FROM state_avg_airports
ORDER BY avg_airports_per_city DESC;