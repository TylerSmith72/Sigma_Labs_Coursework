-- Add a new column for the date_time timestamp
ALTER TABLE laser_incident ADD COLUMN date_time timestamp;

-- Combine date and time into a timestamp, then update the laser_incident table
WITH combine_date_time AS (
	SELECT 
	laser_incident_id,
		TO_TIMESTAMP(
			date_at || ' ' || SUBSTRING(LPAD(time_at::text, 4, '0'), 1, 2) || ':' || SUBSTRING(LPAD(time_at::text, 4, '0'), 3, 2),
			'YYYY-MM-DD HH24:MI'
		) AS new_date_time
	FROM laser_incident
)
UPDATE laser_incident
SET date_time = cdt.new_date_time
FROM combine_date_time AS cdt
WHERE laser_incident.laser_incident_id = cdt.laser_incident_id;

-- Remove old columns
ALTER TABLE laser_incident DROP COLUMN date_at;
ALTER TABLE laser_incident DROP COLUMN time_at;