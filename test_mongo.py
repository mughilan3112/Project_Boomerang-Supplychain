from pymongo import MongoClient

# Connect to MongoDB running in Docker
client = MongoClient("mongodb://root:example@localhost:27017/")

# Use a database
db = client.test_db

# Use a collection
collection = db.test_collection

# Insert a test document
collection.insert_one({"name": "test", "status": "ok"})
print("Inserted successfully!")

# Fetch and print documents
for doc in collection.find():
    print(doc)
