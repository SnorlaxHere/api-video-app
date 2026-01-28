import hmac
import hashlib
import os
import time

SECRET_KEY = os.getenv("VIDEO_TOKEN_SECRET", "default-video-secret")

def generate_playback_token(video_id):
    """Generates a short-lived signed token for a video ID."""
    timestamp = str(int(time.time()))
    message = f"{video_id}:{timestamp}".encode()
    signature = hmac.new(SECRET_KEY.encode(), message, hashlib.sha256).hexdigest()
    return f"{timestamp}:{signature}"


def verify_playback_token(video_id, token):
    """Verifies the playback token signature and expiration."""
    try:
        if ":" not in token:
            print(f"Invalid token format: {token}")
            return False
            
        timestamp, signature = token.split(":")
        
        # Check expiry (e.g., 5 minutes)
        now = int(time.time())
        if now - int(timestamp) > 1800:
            print(f"Token expired. Now: {now}, Token: {timestamp}, Diff: {now - int(timestamp)}")
            return False
            
        message = f"{video_id}:{timestamp}".encode()
        expected_signature = hmac.new(SECRET_KEY.encode(), message, hashlib.sha256).hexdigest()
        
        match = hmac.compare_digest(signature, expected_signature)
        if not match:
            print(f"Signature mismatch. Video: {video_id}, Time: {timestamp}, Got: {signature}, Expected: {expected_signature}")
        return match
    except Exception as e:
        print(f"Token verification exception: {e}")
        return False
