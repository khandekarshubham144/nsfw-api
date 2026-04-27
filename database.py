from pymongo import MongoClient
import uuid
from datetime import datetime

client = MongoClient("mongodb+srv://firsttask:12345@cluster0.epdogp7.mongodb.net/?appName=Cluster0")
db = client["nsfw_db"]
collection = db["logs"]

def save_log(result, confidence):
    log = {
        "request_id": str(uuid.uuid4()),
        "timestamp": datetime.utcnow(),
        "result": result,
        "confidence": confidence
    }
    collection.insert_one(log)