from pymongo import MongoClient
import os
from datetime import datetime
from bson import ObjectId

class Database:
    def __init__(self):
        self.client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017/video_app"))
        self.db = self.client.video_app

    def users(self):
        return self.db.users

    def videos(self):
        return self.db.videos

    def watch_history(self):
        return self.db.watch_history

db = Database()

def serialize_doc(doc):
    if not doc:
        return None
    doc["_id"] = str(doc["_id"])
    return doc
