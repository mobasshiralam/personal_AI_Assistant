# Personal AI Assistant API

## Run locally
1. Activate your virtual environment:
   - Windows: `venv\Scripts\activate`
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Start the app:
   - `uvicorn main:app --reload`
4. Open the docs at `http://127.0.0.1:8000/docs`

## Deployment
- Deploy on Vercel using the included `vercel.json`.
- In production, set `DATABASE_URL` in Vercel to a managed database connection string.
- If `DATABASE_URL` is not set on Vercel, the app falls back to ephemeral SQLite at `/tmp/assistant.db`.
- Ephemeral SQLite is not persistent across serverless restarts.

## Environment
- Add `.env` with optional values such as:
  - `DATABASE_URL=sqlite:///./assistant.db`
  - `GEMINI_API_KEY=your_api_key_here`

## API Endpoints
- `POST /auth/signup`
- `POST /auth/login`
- `GET /`
- `POST /assignments`
- `GET /assignments`
- `GET /assignments/{assignment_id}`
- `DELETE /assignments/{assignment_id}`
