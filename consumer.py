from kafka import KafkaConsumer
from pymongo import MongoClient
from config import KAFKA_BROKER, KAFKA_TOPIC, MONGO_URI, MONGO_DB, MONGO_COLLECTION
import json

consumer = KafkaConsumer(
    KAFKA_TOPIC,
    bootstrap_servers=KAFKA_BROKER,
    auto_offset_reset='earliest',
    group_id='supplychain-group',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
collection = db[MONGO_COLLECTION]

print("Consumer running...")

for message in consumer:
    print("Received:", message.value)
    collection.insert_one(message.value)
    print("Saved to MongoDB")
