SELECT 
	S.state_name,
	COUNT(DISTINCT F.dest) + COUNT(DISTINCT F.origin) AS total_related_airports
FROM state AS S
JOIN city AS C
	USING(state_id)
JOIN airport AS A
	USING(city_id)
JOIN flight AS F
	ON f.origin = A.airport_code
GROUP BY S.state_name
ORDER BY total_related_airports DESC;