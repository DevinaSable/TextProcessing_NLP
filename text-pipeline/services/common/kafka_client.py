from kafka import KafkaProducer, KafkaConsumer
import json, time

KAFKA_BROKER = "kafka:9092"

# def get_producer():
#     return KafkaProducer(
#         bootstrap_servers=KAFKA_BROKER,
#         value_serializer=lambda v: json.dumps(v).encode("utf-8")
#     )

def get_producer():
    while True:
        try:
            producer = KafkaProducer(
                bootstrap_servers=KAFKA_BROKER,
                value_serializer=lambda v: json.dumps(v).encode("utf-8")
            )
            print("Producer connected")
            return producer
        except Exception:
            print("Retrying producer connection...")
            time.sleep(5)

# def get_consumer(topic, group_id):
#     return KafkaConsumer(
#         topic,
#         bootstrap_servers=KAFKA_BROKER,
#         group_id=group_id,
#         value_deserializer=lambda m: json.loads(m.decode("utf-8")),
#         auto_offset_reset="earliest"
#     )

def get_consumer(topic, group_id):
    while True:
        try:
            consumer = KafkaConsumer(
                topic,
                bootstrap_servers=KAFKA_BROKER,
                group_id=group_id,
                value_deserializer=lambda m: json.loads(m.decode("utf-8")),
                auto_offset_reset="earliest"
            )
            print("Connected to Kafka")
            return consumer

        except Exception as e:
            print("Kafka not ready, retrying...", e)
            time.sleep(5)