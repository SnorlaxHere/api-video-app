from pymongo import MongoClient
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/video_app")
client = MongoClient(MONGO_URI)
# Extract DB name from URI if possible, fallback to video_app
db_name = MONGO_URI.split("/")[-1].split("?")[0] if "/" in MONGO_URI.split("//")[-1] else "video_app"
db = client[db_name]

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

def sync():
    print(f"Using database: {db_name}")
    db.videos.delete_many({})
    db.videos.insert_many(videos)
    print("Database synced with real video data.")
    print("Current videos in DB:")
    for v in db.videos.find():
        print(f"- {v['title']} (ID: {v['_id']}, YT: {v['youtube_id']})")

if __name__ == "__main__":
    sync()
