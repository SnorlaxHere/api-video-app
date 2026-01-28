from pymongo import MongoClient
import os
from datetime import datetime

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/video_app")
client = MongoClient(MONGO_URI)
db = client.video_app

videos = [
    {
        "title": "Big Buck Bunny Trailer",
        "description": "The classic open-source animation trailer.",
        "youtube_id": "aqz-KE-bpKQ",
        "thumbnail_url": "https://img.youtube.com/vi/aqz-KE-bpKQ/hqdefault.jpg",
        "is_active": True,
        "created_at": datetime.utcnow()
    },
    {
        "title": "Steve Jobs' Stanford Speech",
        "description": "Stay Hungry, Stay Foolish - The 2005 Stanford Commencement Address.",
        "youtube_id": "UF8uR6Z6KLc",
        "thumbnail_url": "https://img.youtube.com/vi/UF8uR6Z6KLc/hqdefault.jpg",
        "is_active": True,
        "created_at": datetime.utcnow()
    },
    {
        "title": "Costa Rica 4K Nature",
        "description": "Stunning nature visuals from Costa Rica in 4K resolution.",
        "youtube_id": "668nUCeBHyY",
        "thumbnail_url": "https://img.youtube.com/vi/668nUCeBHyY/hqdefault.jpg",
        "is_active": True,
        "created_at": datetime.utcnow()
    }
]

def seed():
    db.videos.delete_many({})
    db.videos.insert_many(videos)
    print("Database seeded with 3 videos.")

if __name__ == "__main__":
    seed()
