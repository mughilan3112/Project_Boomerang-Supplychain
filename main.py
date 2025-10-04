from fastapi import FastAPI
from pymongo import MongoClient
from pydantic import BaseModel

app = FastAPI()

# MongoDB connection
client = MongoClient("mongodb://root:example@localhost:27017")
db = client["supplychain_db"]  # replace with your MONGO_DB
collection = db["orders"]       # replace with your MONGO_COLLECTION

class Order(BaseModel):
    order_id: int
    product: str
    status: str

@app.get("/orders")
def get_orders():
    orders = list(collection.find({}, {"_id": 0}))
    return {"orders": orders}

@app.post("/orders")
def add_order(order: Order):
    collection.insert_one(order.dict())
    return {"message": "Order added successfully"}
