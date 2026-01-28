# Tech Rules & Stack Definition
**Source assignment:** fileciteturn0file0

## Tech Stack
- Frontend (Mobile): React Native (Expo or RN CLI)
- Backend: Python + Flask
- DB: MongoDB (Atlas or local)
- Auth: JWT (Flask-JWT-Extended)
- Password Hashing: bcrypt / passlib
- HTTP Client: Axios (React Native)
- Storage (Mobile): SecureStore / EncryptedStorage (avoid plain AsyncStorage for secrets)
- Environment: python-dotenv
- Dev tools: GitHub, Docker (optional), ngrok for local mobile testing

## Versions (suggested)
- Python 3.10+
- Flask latest stable
- Node 16+
- React Native latest stable (or matching Expo SDK)

## Environment Variables (must be present)
- MONGO_URI
- JWT_SECRET
- JWT_ACCESS_EXPIRES (seconds)
- JWT_REFRESH_EXPIRES (optional)
- YOUTUBE_API_KEY (backend-only)
- FLASK_ENV

## Coding Rules
- Backend:
  - All sensitive logic and validation in backend
  - Never return `youtube_id` or raw watch URLs to client
  - Validate and sanitize all inputs
  - Use structured JSON errors and 4xx/5xx codes
- Frontend:
  - No business logic; purely presentational and pass-through
  - Store tokens securely and use Authorization header
  - Fail fast UI for auth errors and network failures

## Security Rules
- Hash passwords before storing (bcrypt)
- JWT expiry enforced (short-lived access tokens)
- Playback tokens must be signed and short-lived
- CORS: only allow trusted origins (backend)
- Rate limit auth endpoints (especially login)
- Do not log secrets

## Testing
- Unit tests for backend endpoints (auth, dashboard, playback)
- Integration test: end-to-end auth and playback flow (local)
- Manual mobile test: ensure app cannot reconstruct YouTube URLs

## CI / Deployment (recommended)
- Use GitHub Actions to:
  - Run backend tests
  - Lint Python with flake8/ruff
  - Build & test RN app (if using Expo, publish dev builds)
- Deployment:
  - Flask: Host on Render, Heroku, or Cloud Run
  - MongoDB: Atlas
  - Expose HTTPS endpoints only

## AI Usage Policy (for candidate)
- Allowed:
  - Generate boilerplate
  - Create tests and unit skeletons
  - Suggest refactors
- Not allowed:
  - Blindly accept AI-generated security code without review
  - Let AI decide architecture or token signing secrets
