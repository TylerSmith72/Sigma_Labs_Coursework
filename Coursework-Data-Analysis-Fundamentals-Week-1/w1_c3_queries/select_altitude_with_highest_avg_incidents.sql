SELECT ROUND(altitude, -4) AS altitude, count(*) AS incident_count
FROM laser_incident
GROUP BY ROUND(altitude, -4)
ORDER BY incident_count DESC
LIMIT 1;