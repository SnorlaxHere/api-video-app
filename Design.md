# System & Design Document
**Project:** API-First Video App
**Citation:** Assignment source: fileciteturn0file0

## High-Level Architecture
```
[React Native App]
   - Only: UI, JWT storage, API calls, rendering
   - No business logic
        |
        | HTTPS (JWT)
        v
[Flask API]
   - Auth, validation, token signing, video abstraction, proxying
        |
        | MongoDB (Users, Videos)
        v
[MongoDB]
```
External: YouTube (never contacted by client)

## Component Responsibilities
- **Client (React Native)**
  - Screens: Signup, Login, Dashboard, Video Player, Settings
  - Store JWT securely (SecureStore or EncryptedStorage)
  - Request /dashboard and render two tiles
  - Request /video/<id>/stream?token=<playback_token> to obtain playable stream

- **API (Flask)**
  - Authentication endpoints (JWT issued via Flask-JWT-Extended)
  - Dashboard endpoint returning 2 videos
  - Playback endpoint that validates playback tokens and returns a safe stream URL or proxies content
  - Hash passwords with bcrypt/passlib
  - Optional: refresh tokens, rate limiting

- **Database (MongoDB)**
  - Users collection
  - Videos collection
  - Indexes: users.email (unique), videos.is_active

## Data Models
**User Document**
```json
{
  "_id": ObjectId,
  "name": "string",
  "email": "string",
  "password_hash": "string",
  "created_at": ISODate
}
```
**Video Document**
```json
{
  "_id": ObjectId,
  "title": "string",
  "description": "string",
  "youtube_id": "string",
  "thumbnail_url": "string",
  "is_active": true
}
```

## API Contracts (Examples)

### POST /auth/signup
**Request**
```json
{ "name":"", "email":"", "password":"" }
```
**Response**
```json
{ "access_token": "jwt", "user": { "id":"", "name":"", "email":"" } }
```

### POST /auth/login
**Request**
```json
{ "email":"", "password":"" }
```
**Response**
```json
{ "access_token": "jwt", "user": { "id":"", "name":"", "email":"" } }
```

### GET /dashboard
**Headers**
```
Authorization: Bearer <jwt>
```
**Response**
```json
[
  {
    "id": "<video_id>",
    "title": "...",
    "description": "...",
    "thumbnail_url": "...",
    "playback_token": "signed_token"
  },
  { "...second video..." }
]
```

### GET /video/<id>/stream?token=<playback_token>
**Purpose:** Validate playback_token and return a streaming-safe response (temporary URL or proxied stream). Client plays stream using native video player – it never receives YouTube watch URLs.

## Video Abstraction (Recommended: Option B)
- Backend issues a short-lived signed `playback_token` when returning dashboard
- Client calls `/video/<id>/stream?token=...` (with Authorization header)
- Backend verifies:
  - User JWT
  - playback_token signature and expiry
  - video.is_active
- Backend returns either:
  - A signed, time-limited embed-safe URL (if using a CDN/proxy), or
  - A backend proxied stream endpoint that fetches from YouTube server-side and passes an HLS/CORS-safe response to client

**Why Option B:** Stronger security, prevents client from reconstructing YouTube URLs, enables analytics and watch-tracking server-side.

## Sequence: Login -> Dashboard -> Playback
1. User logs in -> receives JWT
2. App requests GET /dashboard with JWT
3. Backend returns 2 videos with playback_token
4. User taps a tile -> app requests /video/<id>/stream?token=... with JWT
5. Backend validates and responds with playable stream
6. App plays stream via native video component

## Operational Concerns
- Token expiry and clock drift: use short expiry + refresh tokens (bonus)
- Rate limiting on auth endpoints
- Logging for playback events (bonus)
- Protect secret keys and restrict access to YOUTUBE_API_KEY in backend only
