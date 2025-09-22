"""An example of a script that sends messages to a Kafka stream."""

import json
from random import choice, randrange
from confluent_kafka import Producer
import time

TOPIC = "supermarket"
MACHINE = ["freezer", "fridge"]


if __name__ == "__main__":

    config = {
        'bootstrap.servers': "localhost:9092",  # Where is the cluster?
    }

    # Create Producer instance
    producer = Producer(config)

    # Optional per-message delivery callback (triggered by poll() or flush())
    # when a message has been successfully delivered or permanently
    # failed delivery (after retries).
    def delivery_callback(err, msg):
        """Displays a message based on delivery status."""
        if err:
            print("ERROR: Message failed delivery: {}".format(err))
        else:
            print(
                "Produced event to topic {topic}: key = {key:12} value = {value:12}".format(
                    topic=msg.topic(), key=msg.key().decode("utf-8"), value=msg.value().decode("utf-8")
                )
            )

    def produce_event():
        """Creates and sends a message to the stream."""
        id = randrange(1, 14)
        machine_type = choice(MACHINE)
        machine_id = machine_type + "_" + str(id)
        temperature = json.dumps(
            {"id": str(id), "type": machine_type, "temp": str(randrange(-10, 3)) + '°c'})
        producer.produce(TOPIC, temperature, machine_id,
                         callback=delivery_callback)

    while True:
        produce_event()  # Make an event
        producer.flush()  # Wait until all events are finished
        time.sleep(randrange(1, 5))  # Pause a random amount of time
