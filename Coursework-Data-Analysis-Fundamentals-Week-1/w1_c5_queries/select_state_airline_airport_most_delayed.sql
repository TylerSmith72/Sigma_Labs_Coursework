SELECT
	s.state_name, 
	f.op_carrier, 
	a.airport_name,
	count(f.*) AS total_delays
FROM state AS s
JOIN city AS c
	USING(state_id)
JOIN airport AS a
	USING(city_id)
JOIN flight AS f
	ON f.origin = a.airport_code
WHERE f.dep_delay > 0 OR f.arr_delay > 0
GROUP BY s.state_name, f.op_carrier, a.airport_name
ORDER BY total_delays DESC;