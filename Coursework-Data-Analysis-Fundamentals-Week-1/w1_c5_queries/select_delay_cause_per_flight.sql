WITH delays AS (
	SELECT 
		index_nr, 
		'carrier_delay' AS delay_type, carrier_delay AS delay_minutes
	FROM flight
	UNION ALL
	SELECT 
		index_nr,
		'weather_delay',
		weather_delay
	FROM flight
	UNION ALL
	SELECT
		index_nr,
		'nas_dely', 
		nas_delay
	FROM flight
	UNION ALL
	SELECT 
		index_nr,
		'security_delay',
		security_delay
	FROM flight
	UNION ALL
	SELECT 
		index_nr,
		'late_aircraft_delay',
		late_aircraft_delay
	FROM flight
),
ranked_delays AS (
	SELECT 
		*,
		ROW_NUMBER() OVER (PARTITION BY index_nr ORDER BY delay_minutes DESC) AS rn
	FROM delays
)
SELECT 
	index_nr,
	delay_type AS top_delay_type,
	delay_minutes AS top_delay_minutes
FROM ranked_delays
WHERE rn = 1
ORDER BY top_delay_minutes DESC;