SELECT s.state_name, count(*) AS airport_count
FROM state s
JOIN city c
	USING(state_id)
JOIN airport a
	USING(city_id)
GROUP BY s.state_name
HAVING state_name ILIKE '%Texas%';