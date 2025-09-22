"""Fetches information about a given country using the 'restcountries' API"""

from requests import get


class APIError(Exception):
    """Describes an error triggered by a failing API call."""

    def __init__(self, message: str, code: int = 500):
        """Creates a new APIError instance."""
        self.message = message
        self.code = code


def fetch_data(country_name: str) -> dict:
    """Returns a dict of country data from the API."""
    response = get(
        f"https://restcountries.com/v3.1/name/{country_name}", timeout=30)

    # if response.status_code != 200:
    #     raise APIError(response.json()["message"],
    #                    response.status_code)
    if response.status_code == 404:
        raise APIError("Unable to locate matching country.", 404)

    if response.status_code == 500:
        raise APIError("Unable to connect to server.", 500)

    return response.json()[0]


def print_data(country_data: dict):
    """Displays country data from a dict."""

    name = country_data["name"]["common"]

    print(f'Name: {name}')


def main():
    """Repeatedly prompts the user for country names and displays the result."""
    print(" ")
    print("####################")
    print("Welcome to the REST Countries Searcher")
    print("####################")
    print(" ")

    while 1:
        entry = input("Search for a country: ")
        print(f"You searched for: {entry}")
        print("Fetching...")
        print(" ")
        try:
            country_data = fetch_data(entry)
            print_data(country_data)
        except APIError as e:
            print(e.message)
        print(" ")


if __name__ == "__main__":
    main()
