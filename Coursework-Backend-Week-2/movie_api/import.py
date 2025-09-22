"""A script to import all of the movies in imdb_movies.csv into the database"""

import csv
import psycopg2


def load_csv(filename: str) -> list[dict]:
    ...


def import_movies_to_database(movies: list[dict]) -> None:
    ...


if __name__ == "__main__":
    movies = load_csv("imdb_movies.csv")
    import_movies_to_database(movies)
