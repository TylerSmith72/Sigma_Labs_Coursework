CREATE OR REPLACE FUNCTION get_average_speed(int, int) -- miles, minutes
RETURNS NUMERIC -- mph
IMMUTABLE
LANGUAGE SQL
AS $$
	SELECT ROUND($1::decimal * (60::decimal / $2), 2)
$$;