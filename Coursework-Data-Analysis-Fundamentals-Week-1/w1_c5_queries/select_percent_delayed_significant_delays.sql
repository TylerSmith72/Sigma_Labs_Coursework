WITH flight_delays AS (
	SELECT count(*) AS total_delays
	FROM flight f
	WHERE dep_delay > 0 OR arr_delay > 0
), 
flight_significant_delays AS (
	SELECT count(*) AS significant_delays
	FROM flight f
	WHERE dep_delay > 30 OR arr_delay > 30
),
total_flights AS (
	SELECT count(*) AS total_flights
	FROM flight f
)
SELECT 
	tf.total_flights,
	ROUND(fd.total_delays::decimal / (fd.total_delays + tf.total_flights) * 100, 2) || '%' AS delayed,
	ROUND(fsd.significant_delays::decimal / (fsd.significant_delays + tf.total_flights) * 100, 2) || '%' AS significantly_delayed
FROM total_flights AS tf
CROSS JOIN flight_delays AS fd
CROSS JOIN flight_significant_delays AS fsd