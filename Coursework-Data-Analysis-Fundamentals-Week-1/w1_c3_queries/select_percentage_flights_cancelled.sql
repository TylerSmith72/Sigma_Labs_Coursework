WITH flights_cancelled AS (
	SELECT f.cancelled, count(*) AS count
	FROM flight f
	GROUP BY f.cancelled
),
total AS (
	SELECT SUM(count) AS total_flights
	FROM flights_cancelled
)
SELECT 
	fc.cancelled,
	fc.count,
	ROUND((fc.count::decimal / t.total_flights) * 100, 2) AS percent_cancelled
FROM flights_cancelled fc,
	total t
WHERE fc.cancelled = '1.0';