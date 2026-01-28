from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, serialize_doc
from bson import ObjectId
from utils.video_utils import generate_playback_token, verify_playback_token
from datetime import datetime
import os
import subprocess
import json

video_bp = Blueprint("video", __name__)

@video_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def dashboard():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 2))
    
    videos_cursor = db.videos().find({"is_active": True}).skip((page - 1) * limit).limit(limit)
    videos = []
    
    for video in videos_cursor:
        video_id = str(video["_id"])
        playback_token = generate_playback_token(video_id)
        
        videos.append({
            "id": video_id,
            "title": video["title"],
            "description": video["description"],
            "thumbnail_url": video["thumbnail_url"],
            "playback_token": playback_token
        })
        
    return jsonify(videos), 200

@video_bp.route("/video/<id>/stream", methods=["GET"])
@jwt_required()
def stream_video(id):
    token = request.args.get("token")
    if not token or not verify_playback_token(id, token):
        return jsonify({"msg": "Invalid or expired playback token"}), 403
    
    video = db.videos().find_one({"_id": ObjectId(id)})
    if not video:
        return jsonify({"msg": "Video not found"}), 404
    
    # Use yt-dlp to get a direct stream URL
    try:
        # Use subprocess to call yt-dlp directly
        # Prefer a single MP4 file (itag 18 is 360p, itag 22 is 720p)
        cmd = [
            "yt-dlp",
            "-g", 
            "-f", "18/best[ext=mp4]/best", 
            "--no-playlist",
            "--no-warnings",
            f"https://www.youtube.com/watch?v={video['youtube_id']}"
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        stream_url = result.stdout.strip()
        # If multiple URLs are returned, take the first one
        if "\n" in stream_url:
            stream_url = stream_url.split("\n")[0]
        print(f"Serving stream URL for {video['youtube_id']}: {stream_url[:50]}...")
        return jsonify({"stream_url": stream_url}), 200
    except Exception as e:
        print(f"yt-dlp error: {e}")
        return jsonify({"msg": f"Failed to generate playable stream: {str(e)}"}), 500

@video_bp.route("/video/<id>/track", methods=["POST"])
@jwt_required()
def track_watch(id):
    user_id = get_jwt_identity()
    db.watch_history().insert_one({
        "user_id": user_id,
        "video_id": id,
        "timestamp": datetime.utcnow()
    })
    return jsonify({"msg": "Watch history updated"}), 200
