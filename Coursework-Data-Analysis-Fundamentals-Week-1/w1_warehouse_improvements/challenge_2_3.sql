-- Delete duplicate states
WITH duplicate_states AS (
	select MAX(state_id ) AS dup_state_id, state_name, state_code, count(*) AS state_count
	from state
	group by state_name, state_code
	HAVING count(*) > 1
)
DELETE FROM state
WHERE state_id IN (
	SELECT dup_state_id FROM duplicate_states WHERE duplicate_states.state_count > 1
);

-- Delete duplicate flights
WITH duplicate_flights AS (
	select 
		MAX(index_nr) AS dup_index_nr,
		fl_date,
		op_carrier,
		tail_num,
		op_carrier_fl_num,
		origin_city_market_id,
		origin_city_market_id,
		origin,
		origin_city_name,
		origin_state_fips,
		origin_wac,
		dest_city_market_id,
		dest,
		dest_city_name,
		dest_state_fips,
		dest_wac,
		crs_dep_time,
		dep_time,
		dep_delay,
		dep_time_blk,
		wheels_off,
		wheels_on,
		taxi_in,
		crs_arr_time,
		arr_time,
		arr_delay,
		arr_time_blk,
		cancelled,
		cancellation_code,
		diverted,
		crs_elapsed_time,
		actual_elapsed_time, 
		air_time,
		distance,
		count(*) AS flight_count
	FROM flight
	GROUP BY 
		fl_date,
		op_carrier,
		tail_num,
		op_carrier_fl_num,
		origin_city_market_id,
		origin_city_market_id,
		origin,
		origin_city_name,
		origin_state_fips,
		origin_wac,
		dest_city_market_id,
		dest,
		dest_city_name,
		dest_state_fips,
		dest_wac,
		crs_dep_time,
		dep_time,
		dep_delay,
		dep_time_blk,
		wheels_off,
		wheels_on,
		taxi_in,
		crs_arr_time,
		arr_time,
		arr_delay,
		arr_time_blk,
		cancelled,
		cancellation_code,
		diverted,
		crs_elapsed_time,
		actual_elapsed_time, 
		air_time,
		distance
	HAVING count(*) > 1
)
DELETE FROM flight
WHERE index_nr IN (
	SELECT dup_index_nr FROM duplicate_flights WHERE duplicate_flights.flight_count > 1
);