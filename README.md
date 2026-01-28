# API-First Video Abstraction App

A full-stack mobile application built with **React Native (Expo)** and **Flask (Python)** that provides a secure, tokenized video playback experience by abstracting YouTube content.

## 🚀 Overview

This project demonstrates an **API-First** architecture where the frontend acts as a thin client, and all business logic, authentication, and video stream generation are handled by a secure backend.

### Key Features
- **JWT Authentication**: Secure user signup, login, and session management.
- **Video Abstraction**: YouTube URLs are never exposed to the client. The backend generates short-lived, signed playback tokens and provides direct stream URLs.
- **Optimized Playback**: Uses the modern `expo-video` library for high-performance playback with native controls.
- **Watch History**: Automatically tracks user engagement.
- **Rate Limiting**: Backend protection against brute-force and abuse.

## 🛠️ Tech Stack

- **Frontend**: React Native, Expo, Expo-Video, React Navigation, Axios.
- **Backend**: Flask, MongoDB (PyMongo), Flask-JWT-Extended, Flask-Limiter.
- **Video Processing**: yt-dlp (server-side).
- **Database**: MongoDB.

## 📦 Installation & Setup

### 1. Prerequisites
- Node.js & npm
- Python 3.10+
- MongoDB (local or Atlas)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) installed and in your system PATH.

### 2. Backend Setup
1. Navigate to the backend folder:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Configure environment variables in `.env`:
   ```env
   MONGO_URI=mongodb://localhost:27017/video_app
   JWT_SECRET=your_super_secret_key
   VIDEO_TOKEN_SECRET=your_video_signing_secret
   ```
5. Seed the database:
   ```bash
   python scripts/seed_videos.py
   ```
6. Start the server:
   ```bash
   python app.py
   ```

### 3. Frontend Setup
1. Navigate to the frontend folder:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the Expo server:
   ```bash
   npx expo start
   ```

## 🔒 Security Architecture

1. **Identity**: Users sign in and receive a JWT access token.
2. **Access**: The `/dashboard` endpoint returns video metadata along with a **Playback Token**—a signed HMAC hash unique to that video and user session.
3. **Streaming**: When a user clicks play, the client requests a stream using the Playback Token. The backend validates the signature/timestamp and uses `yt-dlp` to fetch a direct temporary format URL, which is then played via `expo-video`.

## 📜 License
MIT
