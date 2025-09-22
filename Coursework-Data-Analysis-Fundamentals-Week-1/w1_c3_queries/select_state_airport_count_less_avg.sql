WITH state_airport_count AS (
	SELECT s.state_name, count(*) AS airport_count
	FROM state s
	JOIN city c
		USING(state_id)
	JOIN airport a
		USING(city_id)
	GROUP BY s.state_name
)
SELECT 
	SAC.state_name, 
	SAC.airport_count
FROM state_airport_count AS SAC
WHERE airport_count < (
		SELECT AVG(airport_count)
		FROM state_airport_count
	)
ORDER BY airport_count DESC;