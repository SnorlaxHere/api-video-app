# Product Requirement Document (PRD)
**Project:** API-First Video App (Mobile-Only Client)
**For:** Antigravity / Vibe Coder submission
**Source assignment:** Job Description: Software Engineer (AI-First App & Backend Builder). See original assignment file citation: fileciteturn0file0

## Objective
Build a React Native mobile app that is a *thin client*. All business logic, security controls, and YouTube abstraction must live in a Flask backend. The app must authenticate users, display curated video content (exactly 2 tiles on the dashboard), and play videos without exposing YouTube URLs.

## Success Criteria
- Mobile app contains zero business logic; it only calls APIs, stores JWT, and renders.
- Backend (Flask + MongoDB) implements auth, video APIs, and YouTube abstraction.
- YouTube URLs are never sent to the client.
- JWT-based auth implemented and stored securely on-device.
- Submission items present: GitHub repo, .env.example, README, Loom video, and working endpoints.

## User Personas
- **Primary User:** Logged-in consumer browsing short curated videos.
- **System Actor:** Backend service (Flask) responsible for auth, security, and proxying/abstracting video playback.

## Core Features (MVP)
1. **Auth**
   - Signup (name, email, password)
   - Login (email, password)
   - Store JWT on success
   - /auth/me to return user profile
   - /auth/logout (invalidate or mock)

2. **Dashboard**
   - GET /dashboard returns exactly 2 active video records
   - Each video: thumbnail, title, short description

3. **Video Playback**
   - App requests a playback token or stream via `GET /video/<id>/stream?token=...`
   - Backend validates token and returns a playback URL or proxied stream without exposing YouTube URLs or raw IDs to client

4. **Settings**
   - Show user name & email
   - Logout (clear JWT)

## Non-Goals
- No frontend-side filtering or business logic
- No recommendation engine or ML
- No offline caching or PWA support

## Acceptance Criteria (for reviewers)
- Endpoints: /auth/signup, /auth/login, /auth/me, /auth/logout, /dashboard, /video/<id>/stream
- JWT usage on protected endpoints
- Frontend receives no raw YouTube URLs
- `README.md` and `.env.example` included
- Loom video (3–5 min) explaining architecture & YouTube abstraction

## Bonus (optional)
- Refresh tokens
- Token expiry handling and refresh flow
- Rate limiting on login
- Basic logging and deployment link
