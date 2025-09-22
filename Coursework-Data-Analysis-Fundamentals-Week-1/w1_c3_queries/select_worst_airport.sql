WITH flights_cancelled AS (
	SELECT f.origin, count(*) AS cancelled_count
		FROM flight f
		WHERE f.cancelled = '1.0'
		GROUP BY f.origin
),
flights_diverted AS (
	SELECT f.origin, count(*) AS diverted_count
		FROM flight f
		WHERE f.diverted = '1.0'
		GROUP BY f.origin
),
airport_incident_cancelled_diverted_count AS (
	SELECT 
		a.airport_name,
		count(l.*) AS incident_count,
		fc.cancelled_count AS flights_cancelled, 
		fd.diverted_count AS flights_diverted
	FROM laser_incident l
	JOIN airport a
		USING(airport_id)
	JOIN flights_cancelled fc
		ON fc.origin = a.airport_code
	JOIN flights_diverted fd
		ON fd.origin = a.airport_code
	GROUP BY 
		a.airport_name,
		fc.cancelled_count,
		fd.diverted_count
)
SELECT 
	airport_name,
	COALESCE(aicd.incident_count, 0) + COALESCE(aicd.flights_cancelled, 0) + COALESCE(aicd.flights_diverted, 0) AS total_score
FROM airport_incident_cancelled_diverted_count AS aicd
ORDER BY total_score DESC;