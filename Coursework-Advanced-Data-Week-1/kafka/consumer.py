"""An example of a script that reads messages from a Kafka stream."""

from confluent_kafka import Consumer
from json import loads
from dotenv import load_dotenv
from os import getenv

TOPIC = "lmnh"

if __name__ == "__main__":

    load_dotenv()

    config = {
        # Where is the cluster?
        'bootstrap.servers': getenv("BOOTSTRAP_SERVERS"),
        'security.protocol': getenv("SECURITY_PROTOCOL"),
        'sasl.mechanism': getenv("SASL_MECHANISM"),
        'sasl.username': getenv("USERNAME"),
        'sasl.password': getenv("PASSWORD"),
        "auto.offset.reset": "earliest",  # Where do we start from?
        "group.id": 927341921
    }

    # Create Consumer instance
    consumer = Consumer(config)

    # Subscribe to topic
    consumer.subscribe([TOPIC])

    # Task: Poll for new messages from Kafka and print them.
    #
    # You can use `consumer.poll(1.0)` to get a single message at
    # a time from Kafka.
    #
    while True:
        msg = consumer.poll(1)
        if msg:
            print(msg.value().decode("utf-8"))
        else:
            print("Consumed empty message!")
