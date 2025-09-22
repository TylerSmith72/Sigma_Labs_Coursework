WITH monday_flights AS (
	SELECT 
		fl_date::TIMESTAMP AS flight_day,
		COUNT(*) AS flight_count
	FROM flight
	WHERE EXTRACT(DOW FROM fl_date::TIMESTAMP) = 0
	GROUP BY flight_day
)
SELECT 
	AVG(flight_count) AS avg_monday_flights
FROM monday_flights;