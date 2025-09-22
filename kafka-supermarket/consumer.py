"""An example of a script that reads messages from a Kafka stream."""

from confluent_kafka import Consumer
from json import loads

TOPIC = "supermarket"

if __name__ == "__main__":

    config = {
        'bootstrap.servers': "localhost:9092",  # Where is the cluster?
        "auto.offset.reset": "earliest",  # Where do we start from?
        "group.id": 1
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
            val_dict = loads(msg.value().decode('utf-8'))
            key = msg.key().decode('utf-8')

            type = val_dict["type"]
            temp = int(val_dict["temp"][:-2])

            if type == "fridge" and (temp < -1 or temp > 3):
                if temp < -1:
                    print(f"ERROR: FRIDGE WITH ID {key} IS TOO COLD")
                elif temp > 3:
                    print(f"ERROR: FRIDGE WITH ID {key} IS TOO HOT")

            elif type == "freezer" and (temp > -1):
                print(f"ERROR: FREEZER WITH ID {key} IS TOO HOT")

            else:
                print(
                    f"Consumed event from topic supermarket: key = {msg.key()} value = {msg.value()}")
