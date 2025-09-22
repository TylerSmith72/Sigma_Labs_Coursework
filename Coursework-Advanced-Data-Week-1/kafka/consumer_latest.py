"""An example of a script that reads messages from a Kafka stream."""

from confluent_kafka import Consumer
from json import loads
from dotenv import load_dotenv
from os import getenv
import logging
from datetime import datetime
import argparse
from psycopg2 import connect

TOPIC = "lmnh"


def has_all_keys(value: dict, required_keys: list[str]) -> bool:
    """Returns if the given value dictionary contains all of the required keys."""

    for key in required_keys:
        if key not in value.keys() or key == None:  # Check at, site, val
            logging.warning("Invalid: Missing key '%s'", key)
            return False

        # Check type if needed
        if key == "val" and value["val"] == -1 and "type" not in value.keys():
            logging.warning("Invalid: Missing key 'type': %s", value)
            return False

    return True


def has_all_correct_types(value: dict) -> bool:
    """Returns if the given value's keys are all the correct data type."""

    try:
        at_date = datetime.fromisoformat(value["at"])
        site_int = int(value["site"])
        val_int = int(value["val"])

        # if value["type"] != None:
        #     type_int = int(value["type"])
        if val_int == -1:
            type_int = int(value["type"])

        return True
    except Exception as e:
        logging.warning("Invalid: Key has incorrect data type: %s", e)
        return False


def has_keys_in_range(value: dict) -> bool:
    """Returns if the keys in the given value are in their correct range of values."""

    if int(value["val"]) > 4 or int(value["val"]) < -1:
        logging.warning("Invalid: Value out of range for key 'val': %s", value)
        return False

    if int(value["val"]) == -1 and int(value["type"]) not in [0, 1]:
        logging.warning(
            "Invalid: Value out of range for key 'type': %s", value)
        return False

    return True


def insert_request(cur, exhibition_id: int, event_at: datetime, request_value, request_description):
    """Inserts the request data into the database."""

    logging.info("Inserting request.")

    # Insert request
    cur.execute("""
                INSERT INTO request (request_value, request_description)
                VALUES (%s, %s) RETURNING request_id""", (
        request_value, request_description))

    request_id = cur.fetchone()

    # Insert request interaction
    cur.execute("""INSERT INTO request_interaction (exhibition_id, request_id, event_at)
                VALUES (%s, %s, %s)""", (
        exhibition_id, request_id, event_at))


def insert_rating(cur, exhibition_id: int, event_at: datetime, rating_value, rating_description):
    """Inserts the rating data into the database."""

    logging.info("Inserting rating.")

    # Insert rating
    cur.execute("""INSERT INTO rating (rating_value, rating_description)
                VALUES (%s, %s) RETURNING rating_id""",
                (rating_value, rating_description))

    rating_id = cur.fetchone()

    # insert rating interaction
    cur.execute("""INSERT INTO rating_interaction (exhibition_id, rating_id, event_at)
                VALUES (%s, %s, %s)""",
                (exhibition_id, rating_id, event_at))


def insert_row_into_database(row: dict):
    with conn.cursor() as cur:
        logging.info("Started inserting rows.")

        event_at = datetime.fromisoformat(row['at'])
        public_id = f"EXH_0{row['site']}"
        val = int(row['val'])

        cur.execute(
            "SELECT exhibition_id FROM exhibition WHERE public_id = %s", [
                public_id]
        )

        result = cur.fetchone()

        if result is None:
            logging.error("Exhibition not found: {public_id}")
            return False

        exhibition_id = result[0]

        if val == -1:  # Request
            request_value = int(float(row['type']))
            request_description = "Assistance" if request_value == 0 else "Emergency"

            insert_request(cur, exhibition_id, event_at,
                           request_value, request_description)

        else:  # Rating
            rating_value = val
            rating_description = "Customer Rating"

            insert_rating(cur, exhibition_id, event_at,
                          rating_value, rating_description)

        logging.info("Row inserted.")

        conn.commit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("logging", choices=["log"])

    args = parser.parse_args()

    if args.logging == "log":
        logging.basicConfig(filename="log.txt",
                            encoding='utf-8', level=logging.DEBUG)
    else:
        logging.basicConfig(encoding='utf-8', level=logging.DEBUG)

    load_dotenv()

    config = {
        # Where is the cluster?
        'bootstrap.servers': getenv("BOOTSTRAP_SERVERS"),
        'security.protocol': getenv("SECURITY_PROTOCOL"),
        'sasl.mechanism': getenv("SASL_MECHANISM"),
        'sasl.username': getenv("USERNAME"),
        'sasl.password': getenv("PASSWORD"),
        "auto.offset.reset": "earliest",  # Where do we start from?
        "group.id": 98765748392
    }

    conn = connect(
        dbname=getenv("DB_NAME"),
        user=getenv("DB_USER"),
        password=getenv("DB_PASS", ""),
        port=getenv("DB_PORT", "5432"),
        host=getenv("DB_HOST")
    )

    # Create Consumer instance
    consumer = Consumer(config)

    # Subscribe to topic
    consumer.subscribe([TOPIC])

    while True:
        msg = consumer.poll(1)
        if msg:
            value = loads(msg.value().decode("utf-8"))
            required_keys = ["at", "site", "val"]
            required_types = [str, str, int, int]

            if not has_all_keys(value, required_keys):
                continue
            if not has_all_correct_types(value):
                continue
            if not has_keys_in_range(value):
                continue
            insert_row_into_database(value)
            print(value)

        else:
            print("Consumed empty message!")
