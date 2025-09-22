CREATE OR REPLACE FUNCTION get_simple_laser_colour(colour VARCHAR)
RETURNS VARCHAR
IMMUTABLE
LANGUAGE plpythonu
AS $$
	import re

	if not colour:
		return None

	colour_lower = colour.strip().lower()
	
	unknown_variants = ["unkn","unknown","unkwn","nan","phx"]
	multicolour_variants = ["multi-color","multiple","multicolored","multi-colored","multi colored"]

	if colour_lower in unknown_variants:
		return "Unknown"
	elif colour_lower in multicolour_variants:
		return "Multi Colored"

	first_colour = re.split(r'[ -/,]+', colour)[0]
	return first_colour
$$;