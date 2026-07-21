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
- Set `DATABASE_URL` in Vercel to a managed database connection string for production.
- Local SQLite is only for development.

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
