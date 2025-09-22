

from typing import Any
from psycopg2 import connect
from psycopg2.extensions import connection
from psycopg2.extras import RealDictCursor
from datetime import date


def get_db_connection() -> connection:
    """Returns a live connection from the database."""
    conn = connect(dbname="movie_db", cursor_factory=RealDictCursor)

    return conn


def get_movie_by_id(conn: connection, movie_id: int) -> dict[str, Any]:
    """Returns details of a single movie based on ID."""
    cur = conn.cursor()

    query = """
        SELECT *
        FROM movie 
        WHERE id = %s;
    """
    # Execute an SQL command
    cur.execute(query, [movie_id])

    # Retrieve the results from the cursor
    results = cur.fetchall()

    # Close the cursor, as its task is complete
    cur.close()

    return results


def insert_new_language(conn: connection, language_name: str) -> int:
    """Inserts a new language into the database, returning its ID."""
    cur = conn.cursor()

    query = """
        INSERT INTO language
        (language_name)
        VALUES (%s)
        RETURNING id
    """
    # Execute an SQL command
    cur.execute(query, [language_name])

    # Retrieve the results from the cursor
    results = cur.fetchall()

    # Close the cursor, as its task is complete
    cur.close()

    return results


def get_movies(conn: connection, search: str = None,
               sort_by: str = None, sort_order: str = None) -> list[dict]:
    cur = conn.cursor()

    query = f"""
        SELECT *
        FROM movie
        WHERE title ILIKE '%{search}%'
        ORDER BY {sort_by} {sort_order};
    """

    # Execute an SQL command
    cur.execute(query)

    # Retrieve the results from the cursor
    results = cur.fetchall()

    # Close the cursor, as its task is complete
    cur.close()

    return results


def create_movie(conn: connection, title: str, release_date: date,
                 genre: str, overview: str, status: str, budget: int,
                 revenue: int, country: str, language: str, orig_title) -> dict:
    cur = conn.cursor()

    query = """
        WITH insert_language AS (
            INSERT INTO language
            (language_name)
            SELECT %(language_name)s
            WHERE NOT EXISTS (
                SELECT id FROM language WHERE language_name = %(language_name)s
            )
            RETURNING id
        ),
        lang_id AS (
            SELECT id FROM insert_language
            UNION ALL
            SELECT id FROM language WHERE language_name = %(language_name)s
        ),
        insert_country AS (
            INSERT INTO country
            (country_name)
            SELECT %(country)s
            WHERE NOT EXISTS (
                SELECT id FROM country WHERE country_name = %(country)s
            )
            RETURNING id
        ),
        country_id AS (
            SELECT id FROM insert_country
            UNION ALL
            SELECT id FROM country WHERE country_name = %(country)s
        )
        INSERT INTO movie(
            title, 
            release_date, 
            overview, 
            orig_title, 
            movie_status, 
            language_id, 
            budget, 
            revenue, 
            country_id
        )
        VALUES (
            %(title)s,
            %(release_date)s,
            %(overview)s,
            %(orig_title)s,
            %(movie_status)s,
            (SELECT id FROM lang_id),
            %(budget)s,
            %(revenue)s,
            (SELECT id FROM country_id)
        )
        RETURNING *;
    """

    # Execute an SQL command
    cur.execute(query, {"title": title, "release_date": release_date, "overview": overview,
                "orig_title": orig_title, "movie_status": status, "budget": budget, "revenue": revenue,
                        "language_name": language, "country": country})

    # Retrieve the results from the cursor
    results = cur.fetchall()

    # Close the cursor, as its task is complete
    cur.close()

    return results


def delete_movie(conn: connection, movie_id: int) -> bool:
    cur = conn.cursor()

    genre_query = """
        DELETE FROM movie_genres
        WHERE movie_id = %(movie_id)s;
    """

    # Execute an SQL command
    cur.execute(genre_query, {"movie_id": str(movie_id)})

    query = """
        DELETE FROM movie
        WHERE id = %(movie_id)s;
    """

    # Execute an SQL command
    cur.execute(query, {"movie_id": str(movie_id)})

    # Retrieve the results from the cursor
    results = cur.rowcount

    # Close the cursor, as its task is complete
    cur.close()

    return results


def get_movies_by_genre(conn: connection, genre_id: int) -> list[dict[str, Any]]:
    cur = conn.cursor()

    query = """
        SELECT M.*
        FROM movie AS M
        JOIN movie_genres AS MG
            ON M.id = MG.movie_id
        JOIN genre AS G
            ON G.id = MG.id
        WHERE G.id = %(genre_id)s
    """

    # Execute an SQL command
    cur.execute(query, {"genre_id": str(genre_id)})

    # Retrieve the results from the cursor
    results = cur.fetchall()

    # Close the cursor, as its task is complete
    cur.close()

    return results


def get_movie_by_country(conn: connection, country_code, sort_by: str = None,
                         sort_order: str = None) -> list[dict]:
    cur = conn.cursor()

    query = f"""
        SELECT *
        FROM movie AS M
        JOIN country AS C
            ON M.country_id = C.id
        WHERE C.country_name ILIKE '{country_code}'
        ORDER BY {sort_by} {sort_order};
    """

    # Execute an SQL command
    cur.execute(query)

    # Retrieve the results from the cursor
    results = cur.fetchall()

    # Close the cursor, as its task is complete
    cur.close()

    return results


if __name__ == "__main__":

    conn = get_db_connection()

    print(get_movie_by_id(conn, 1))
    print(insert_new_language(conn, "Welsh"))
    print(get_movies_by_genre(conn, 2))

    conn.commit()
    conn.close()
