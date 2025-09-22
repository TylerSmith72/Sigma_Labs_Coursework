from confluent_kafka.admin import AdminClient, NewTopic

admin_client = AdminClient({
    "bootstrap.servers": "localhost:9092"
})

my_topic = NewTopic("Tyler")
sl_topic = NewTopic("sigma_labs")
supermarket_topic = NewTopic("supermarket")

admin_client.create_topics([my_topic, sl_topic, supermarket_topic])

print(admin_client.list_topics())
