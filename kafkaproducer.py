from kafka import KafkaProducer
from config import KAFKA_BROKER, KAFKA_TOPIC
from models import Order
import json
import time

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda v: json.dumps(v.__dict__).encode('utf-8')
)

orders = [
    Order(1, "Laptop", "Pending"),
    Order(2, "Phone", "Shipped"),
    Order(3, "Monitor", "Delivered")
]

for order in orders:
    producer.send(KAFKA_TOPIC, order)
    print("Sent:", order)
    time.sleep(1)

producer.flush()
print("All messages sent!")
