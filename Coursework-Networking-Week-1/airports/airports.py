import requests as req
from rich.prompt import Prompt
from rich.console import Console
from rich.table import Table
import argparse
import json
import os
from datetime import datetime

API_KEY = "0c68cb66-eb75-4939-b736-6dafc23de110"
WEATHER_API_KEY = "5de7bd88036d49bf85670456251807"
OUTPUT_DIRECTORY = "output"

# Instead of using print(), you should use the Console from Rich instead.
console = Console(record=True)


def load_weather_for_location(lat: str, lng: str) -> dict:
    """Given a location, load the current weather for that location"""
    res = req.get(
        f"http://api.weatherapi.com/v1/current.json?key={WEATHER_API_KEY}&q={lat},{lng}&aqi=no")

    if res.status_code == 200:
        return res.json()
    return {}


def render_flights(flights: list) -> None:
    """Render a list of flights to the console using the Rich Library

    Consider using Panels, Grids, Tables or any of the more advanced
    features of the library"""

    if not flights or len(flights) <= 0:
        console.print("[bold red] No flights found.[/bold red]")

    table = Table(
        title=f"Flights From {flight_data[0]["dep_iata"]}", show_lines=True)

    table.add_column("Flight", justify="left", style="bold")
    table.add_column("From", justify="center", style="cyan")
    table.add_column("Departure Time (UTC)", style="cyan")
    table.add_column("To", justify="center", style="magenta")
    table.add_column("Arrival Time (UTC)", style="magenta")
    table.add_column("Duration", justify="right", style="green")
    table.add_column("Weather", style="blue")

    for flight in flights:
        flight_iata = flight.get("flight_iata", "N/A")
        dep_iata = flight.get("dep_iata", "N/A")
        dep_time = flight.get("dep_time_utc", "N/A")
        arr_iata = flight.get("arr_iata", "N/A")
        arr_time = flight.get("arr_time_utc", "N/A")
        duration = f"{flight.get("duration", "N/A")} min"

        weather = flight.get("destination_weather", {})
        if weather and isinstance(weather, dict):
            current_weather = weather.get("current", {})
            condition = current_weather.get(
                "condition", {}).get("text", "Unknown")
            temp_c = current_weather.get("temp_c", "N/A")
            weather_str = f"{condition}, {temp_c}°C"
        else:
            weather_str = "Unknown"

        table.add_row(flight_iata, dep_iata, dep_time,
                      arr_iata, arr_time, duration, weather_str)

    console.print(table)


def get_flights_from_iata(iata: str) -> list:
    """Given an IATA get the flights that are departing from that airport from Airlabs"""
    res = req.get(
        f"https://airlabs.co/api/v9/schedules?dep_iata={iata}&api_key={API_KEY}")

    return res.json().get("response")


def load_airport_JSON() -> list[dict]:
    """Returns airport information loaded from a file."""
    f = open("airports.json")

    airport_data = json.load(f)

    f.close()

    return airport_data


def find_airports_from_name(name: str, airport_data: list) -> list:
    """
    Find an airport from the airport_data given a name
    Could return one or more airport objects
    """
    found_airports = []

    for airport in airport_data:
        if airport["name"] != None and name in airport["name"]:
            found_airports.append(airport)

    return found_airports


def map_iata_to_coords(airport_data: list) -> dict:
    """Creates a lookup dictionary of IATA codes to Lat. and Lon."""
    data = {}

    for airport in airport_data:
        iata = airport.get("iata")
        lat = airport.get("lat")
        lon = airport.get("lon")

        if iata and lat and lon:
            data[iata] = lat, lon
    return data


def get_unique_iatas(flight_data: list) -> set:
    """Extracts a set of unique IATA codes from the given flight data."""
    return set(flight["arr_iata"] for flight in flight_data if flight.get("arr_iata"))


def get_destination_weather_data(destination_iatas: set, iata_to_coords: dict) -> dict:
    """Fetches weather data for each IATA using coordinates."""

    destination_weather = {}

    for iata in destination_iatas:
        coords = iata_to_coords.get(iata)
        if coords:
            lat, lon = coords
            weather = load_weather_for_location(lat, lon)
            destination_weather[iata] = {
                "lat": lat,
                "lon": lon,
                "weather": weather
            }
        else:
            console.print(f"[yellow]No coordinates found for {iata}[/yellow]")

    return destination_weather


def update_flights_with_weather(flight_data: list, destination_weather: dict) -> list:
    """Updates each flight with lat, lon and weather data if available."""
    updated_data = []

    for flight in flight_data:
        destination_iata = flight.get("arr_iata")

        if destination_iata in destination_weather:
            updated_flight = {
                **flight,
                "destination_lat": destination_weather[destination_iata]["lat"],
                "destination_lon": destination_weather[destination_iata]["lon"],
                "destination_weather": destination_weather[destination_iata]["weather"]
            }
            updated_data.append(updated_flight)
        else:
            updated_data.append(flight)

    return updated_data


def get_airport_name_from_user_or_args(args) -> str:
    """Get airport name from args or prompt the user."""
    if args.airport:
        return args.airport.title()
    return input("Please enter an airport name: ").title()


def get_matching_airports(airport_name: str, airport_data: list) -> list:
    """Loop until at least one matching airport is found."""
    matches = find_airports_from_name(airport_name, airport_data)

    while not matches:
        airport_name = input(
            "Airport not found! Please enter another name: ").title()
        matches = find_airports_from_name(airport_name, airport_data)

    return matches


def choose_from_multiple_airports(matches: list) -> dict:
    """Prompt user to select one if multiple airports are found."""
    if len(matches) == 1:
        return matches[0]

    airport_names = [airport["name"] for airport in matches]
    chosen_name = Prompt.ask(
        "Multiple airports found, please chose one: ", choices=airport_names)

    return next(airport for airport in matches if airport["name"] == chosen_name)


def export_html(filename: str):
    """Exports rich Console output to given filename as HTML file.
    Args:
        filename (str): Given file name (current time)
    """
    target_directory = f"{OUTPUT_DIRECTORY}/html"

    if not os.path.isdir(target_directory):
        os.makedirs(target_directory)

    target_file = f"{target_directory}/{filename}"
    console.save_html(target_file)
    console.print(f"[green]Exported as HTML: {target_file}[/green]")


def export_json(filename: str, data: list):
    """Exports flight data as JSON file.
    Args:
        filename (str): Given file name (current_time)
        data (list): Flight data from one airport"""

    target_directory = f"{OUTPUT_DIRECTORY}/json"

    if not os.path.isdir(target_directory):
        os.makedirs(target_directory)

    target_file = f"{target_directory}/{filename}"

    with open(target_file, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=2)

    console.print(f"[green]Exported as JSON: {target_file}[/green]")


if __name__ == "__main__":
    possibleChoices = []
    airport_data = load_airport_JSON()

    parser = argparse.ArgumentParser()
    parser.add_argument("--airport")
    parser.add_argument("--export", choices=["h", "j"])
    args = parser.parse_args()

    airport_name = get_airport_name_from_user_or_args(args)

    possible_matches = get_matching_airports(airport_name, airport_data)

    airport_object = choose_from_multiple_airports(possible_matches)

    print(
        f"You are searching for {airport_object["name"]} (IATA: {airport_object["iata"]}).")

    flight_data = get_flights_from_iata(
        airport_object["iata"])     # Related flight's data

    # Map of IATA codes to Lat, Lon
    iata_to_coords = map_iata_to_coords(airport_data)

    destination_iatas = get_unique_iatas(
        flight_data)       # Set of unique iata codes

    destination_weather = get_destination_weather_data(     # Get weather for destination IATAs
        destination_iatas, iata_to_coords)

    final_flight_data = update_flights_with_weather(
        flight_data, destination_weather)

    render_flights(final_flight_data)

    if args.export == 'h':
        filename = f"{airport_object["iata"]}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.html"
        export_html(filename)
    elif args.export == 'j':
        filename = f"{airport_object["iata"]}_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.json"
        export_json(filename, final_flight_data)
