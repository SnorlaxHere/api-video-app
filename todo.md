# todo.md
API-First Video App – 24hr Plan (actionable tasks & commands)

## Setup (Hour 0–1)
- [ ] Fork repo and create `frontend/` and `backend/` folders
- [ ] Create `.gitignore`, `README.md`, `.env.example`
- Commands:
  - `git init && git remote add origin <repo>`
  - `mkdir frontend backend`

## Backend (Hour 1–7)
- Flask bootstrap:
  - `python -m venv venv`
  - `source venv/bin/activate` (or `venv\Scripts\activate` on Windows)
  - `pip install flask flask-jwt-extended pymongo passlib python-dotenv`
- Create app structure:
  - `backend/app.py`
  - `backend/routes/auth.py`
  - `backend/routes/video.py`
  - `backend/models.py`
- Implement:
  - Signup (`/auth/signup`) – hash passwords with bcrypt
  - Login (`/auth/login`) – issue JWT
  - /auth/me – return user info
  - /dashboard – return 2 videos with playback_token
  - /video/<id>/stream – validate token and return safe stream
- Seed videos script:
  - `backend/scripts/seed_videos.py`

## Frontend (Hour 10–14)
- Create RN app:
  - `npx react-native init mobile` (or `npx create-expo-app mobile`)
- Implement screens:
  - Auth: Signup, Login
  - Dashboard: fetch `/dashboard`
  - Video Player: call `/video/<id>/stream?token=...` and play
  - Settings: /auth/me and logout
- Store JWT:
  - Use `expo-secure-store` or `react-native-encrypted-storage`

## Integration & Testing (Hour 14–18)
- Use `ngrok` to expose local Flask to mobile if testing locally
- Test flows:
  - Signup -> Login -> Dashboard -> Playback
- Debugging:
  - Check headers, token expiry, CORS

## Hardening (Hour 18–22)
- Add token expiry checks
- Add basic logging for backend
- Add rate limiting for login (Flask-Limiter)
- Add README and .env.example

## Submission (Hour 22–24)
- Record 3–5 min Loom covering:
  - Architecture decisions
  - JWT flow
  - YouTube abstraction
  - Where AI helped
- Push code to GitHub, ensure README has setup steps
- Submit via provided form
