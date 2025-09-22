ALTER TABLE city RENAME COLUMN name TO city_name;
ALTER TABLE state RENAME COLUMN state TO state_name;

ALTER TABLE flight DROP COLUMN "taxi_out";

ALTER TABLE flight RENAME COLUMN "   taxi_out" TO taxi_out;
ALTER TABLE laser_incident RENAME COLUMN "  flight_id " TO flight_id;
ALTER TABLE laser_incident RENAME COLUMN "laser_incident_id     " TO laser_incident_id;