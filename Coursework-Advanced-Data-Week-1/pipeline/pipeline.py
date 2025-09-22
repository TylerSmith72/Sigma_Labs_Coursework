"""Fetches data from an S3 bucket, merges the data and uploads it to a database."""

from os import getenv
import logging
import argparse
import csv
from datetime import datetime
from boto3 import client
from dotenv import load_dotenv

from psycopg2 import connect


from extract import download_all_from_bucket_with_name_and_type, combine_csv_files, filter_files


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


def insert_csv_data(conn, row_count: int) -> bool:
    """Inserts the CSV data from a file into the database."""

    logging.info("Uploading new CSV data.")

    with open("./data/combined_lmnh_data.csv", newline='') as csv_file:
        logging.info("Reading CSV data.")
        reader = csv.DictReader(csv_file)
        rows = list(reader)

        if row_count == None:
            row_count = len(rows)
            logging.info(
                f"No 'row_count' given, defaulting to all rows ({row_count} rows).")

        with conn.cursor() as cur:
            logging.info("Started inserting rows.")

            for i, row in enumerate(rows):

                if i >= row_count:
                    break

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

                logging.info(f"{i} rows inserted.")

        conn.commit()
        return True


def str2bool(v):
    """Converts a string to a boolean."""
    if isinstance(v, bool):
        return v

    if v.lower() in ('yes', 'true', 't', 'y', '1'):
        return True

    if v.lower() in ('no', 'false', 'f', 'n', '0'):
        return False

    raise argparse.ArgumentTypeError('Boolean value expected.')


def get_arguments() -> tuple:
    """Returns the bucket_name, row_count and log_output arguments from when the command was run."""
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "bucket", help="The name of the S3 bucket that you would like to download from.")
    parser.add_argument(
        "row_count", nargs="?", default=None, help="The number of rows you would like to upload to your database.")
    parser.add_argument(
        "log_file", nargs="?", default=False, help="Enable logging to a file. (True/False)")

    args = parser.parse_args()

    bucket_name = args.bucket
    row_count = args.row_count
    log_output = str2bool(args.log_file)

    return bucket_name, row_count, log_output


def setup_logging(log_output: bool):
    if log_output is True:
        logging.basicConfig(filename='log.log',
                            encoding='utf-8', level=logging.INFO)
    else:
        logging.basicConfig(level=logging.INFO)


if __name__ == "__main__":
    bucket_name, row_count, log_output = get_arguments()

    setup_logging(log_output)

    load_dotenv()

    conn = connect(
        dbname=getenv("DB_NAME"),
        user=getenv("DB_USER"),
        password=getenv("DB_PASS", ""),
        port=getenv("DB_PORT", "5432"),
        host=getenv("DB_HOST")
    )

    files_to_keep = [
        "combined_lmnh_data.csv"
    ]

    s3_client = client("s3",
                       aws_access_key_id=getenv("AWS_ACCESS_KEY"),
                       aws_secret_access_key=getenv("AWS_SECRET_KEY"))

    logging.info("Downloading files from S3 bucket.")
    download_all_from_bucket_with_name_and_type(
        s3_client, bucket_name)

    logging.info("Combining CSV data into one file.")
    combine_csv_files()

    logging.info("Removing unnecessary files.")
    filter_files(files_to_keep)

    insert_csv_data(conn, row_count)
