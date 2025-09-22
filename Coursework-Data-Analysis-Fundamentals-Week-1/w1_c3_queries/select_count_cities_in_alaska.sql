SELECT s.state_name, COUNT(*) city_count
FROM city c 
JOIN state s 
	USING(state_id)
GROUP BY s.state_name
HAVING state_name ILIKE '%Alaska%';