"""Small example connecting to S3"""

from os import getenv, path, listdir, remove
from boto3 import client
from dotenv import load_dotenv
import pandas as pd


def is_matching_prefix(prefixes: list[str], name: str) -> bool:
    """Returns if a name starts with any of the given prefixes."""
    matches_prefix = False
    for prefix in prefixes:
        if name.startswith(prefix):
            matches_prefix = True

    return matches_prefix


def is_matching_extension(extensions: list[str], name: str) -> bool:
    """Returns if a name ends with any of the given extensions."""
    matches_extension = False
    for ext in extensions:
        if name.endswith(ext):
            matches_extension = True

    return matches_extension


def get_bucket_names(s3) -> list[str]:
    """Returns a list of bucket names only"""

    return [bucket["Name"] for bucket in s3.list_buckets()["Buckets"]]


def get_file_names_for_bucket(s3, bucket_name: str) -> list[str]:
    """Returns a list of filenames in a specified bucket."""

    return [o["Key"] for o in s3.list_objects_v2(Bucket=bucket_name)["Contents"]]


def download_all_from_bucket(s3, bucket_name: str):
    files = get_file_names_for_bucket(s3, bucket_name)

    for file in files:
        s3.download_file(bucket_name,
                         file, f"./data/{file}")


def download_file_from_bucket(s3, bucket_name: str, file_name: str):
    s3.download_file(bucket_name, file_name, f"./data/{file_name}")


def download_all_from_bucket_with_name_and_type(s3, bucket_name: str):
    prefixes = ["lms_exhibition_", "lmnh_exhibition_", "lmnh_hist_data_"]
    extensions = ["json", "csv"]

    response = s3.list_objects_v2(Bucket=bucket_name)

    if "Contents" in response:
        for obj in response["Contents"]:
            file = obj["Key"]

            if is_matching_prefix(prefixes, file) and is_matching_extension(extensions, file):
                s3.download_file(bucket_name,
                                 file, f"./data/{file}")


def combine_csv_files():
    folder_path = "./data"

    csv_files = ["lmnh_hist_data_0.csv",
                 "lmnh_hist_data_1.csv", "lmnh_hist_data_2.csv", "lmnh_hist_data_3.csv"]

    # Combine using dataframes
    csv_dataframes = [pd.read_csv(path.join(folder_path, file))
                      for file in csv_files]

    csv_combined_df = pd.concat(csv_dataframes, ignore_index=True)

    # Save to CSV
    csv_combined_df.to_csv(
        f"{folder_path}/combined_lmnh_data.csv", index=False)


def filter_files(files_to_keep: list[str]):
    folder_path = "./data"

    for filename in listdir(folder_path):
        file_path = path.join(folder_path, filename)

        if path.isfile(file_path) and filename not in files_to_keep:
            remove(file_path)


if __name__ == "__main__":
    load_dotenv()

    files_to_keep = [
        "combined_lmnh_data.csv",
        "lmnh_exhibition_bugs.json",
        "lmnh_exhibition_cave.json",
        "lmnh_exhibition_dino.json",
        "lmnh_exhibition_explorer.json",
        "lmnh_exhibition_pollution.json",
        "lmnh_exhibition_whales.json"
        # "lms_exhibition_asimov.json",
        # "lms_exhibition_planets.json",
        # "lms_exhibition_poison.json"
    ]

    s3_client = client("s3",
                       aws_access_key_id=getenv("AWS_ACCESS_KEY"),
                       aws_secret_access_key=getenv("AWS_SECRET_KEY"))

    print(get_bucket_names(s3_client))

    download_all_from_bucket_with_name_and_type(
        s3_client, "sigma-resources-museum")

    combine_csv_files()

    filter_files(files_to_keep)
