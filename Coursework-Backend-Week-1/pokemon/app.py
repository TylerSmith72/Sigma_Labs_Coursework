"""An API for pokemon data."""

from json import load
# Import the libraries we need.
# Flask is the framework we're using to create an API
from flask import Flask
# JSON is a nifty library which allows us to load JSON files into Python dict and vice versa.
# Hint, have a look at the docs for 'json'. We can't send Python dicts back to the server...
# https://docs.python.org/3/library/json.html


# Makes sure that our Flask server refers to our file ("app.py")
app = Flask(__name__)

# Load the pokemon.json data into a dict
with open("pokemon.json", encoding="utf-8", mode="r") as pf:
    pokemon_data = load(pf)

# Load the pokemon_types.json data into a dict
with open("pokemon_types.json", encoding="utf-8", mode="r") as ptf:
    pokemon_types = load(ptf)


@app.route("/", methods=["GET"])
def pokemon():
    """Add some routing. This is the first thing you'll see!"""
    return "I wanna be the very best, that no one ever was...!"


@app.route("/pokemon", methods=["GET"])
def get_all_pokemon():
    """Fetches all info about all pokemon."""

    return pokemon_data


@app.route("/pokemon/<int:pokemon_id>", methods=["GET"])
def get_pokemon_by_id(pokemon_id: int):
    """Return all info about a specific pokemon"""

    for found_pokemon in pokemon_data:
        if found_pokemon.get("id") == pokemon_id:
            return found_pokemon

    return {}


@app.route("/pokemon/<int:pokemon_id>/types", methods=["GET"])
def get_pokemon_types_by_id(pokemon_id: int):
    """Return the types for a specific pokemon"""

    types = []
    for found_pokemon in pokemon_types:
        if found_pokemon.get("pokemon_id") == pokemon_id:
            types.append(found_pokemon.get("type"))

    if len(types) > 0:
        return types
    return {}


@app.route("/pokemon/type/<string:pokemon_type>", methods=["GET"])
def get_pokemon_by_type(pokemon_type: str):
    """Returns a list of pokemon with a specific type."""

    # Process Data
    found_pokemon_id = []
    for found_pokemon in pokemon_types:
        if found_pokemon.get("type") == pokemon_type:
            found_pokemon_id.append(found_pokemon.get("pokemon_id"))

    found_pokemon_data = []
    for pokemon_id in found_pokemon_id:
        if pokemon_id < len(pokemon_data):
            found_pokemon_data.append(pokemon_data[pokemon_id-1])

    # Send Response Based On Result
    if found_pokemon_data:
        return found_pokemon_data, 200

    return [], 404


if __name__ == "__main__":
    app.config['TESTING'] = True
    app.config['DEBUG'] = True
    app.run(debug=True, host="0.0.0.0", port=5000)
