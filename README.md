# Market Intelligence Engine

V1 full-stack app for researching digital product niches and producing evidence-based Opportunity Scores for beginner-friendly faceless social media products.

## Stack

- Frontend: Next.js + Tailwind CSS
- Backend: FastAPI + SQLAlchemy
- Database: PostgreSQL (SQLite fallback for local development)
- AI: OpenAI API (deterministic heuristic fallback when not configured)
- Search discovery: SerpAPI or Google Custom Search API (mock fallback when not configured)

## Quick start

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
cp .env.example .env.local
npm install
npm run dev
```

Open http://localhost:3000.

## Environment variables

See `backend/.env.example` and `frontend/.env.example`.

## V1 workflow

1. Create a project with a niche name.
2. Run full research to discover URLs, extract evidence, score signals, and generate a report.
3. Review project details and compare niches from the dashboard or compare page.

## Docker deployment

```bash
docker compose up --build
```

The compose stack starts PostgreSQL, FastAPI at http://localhost:8000, and Next.js at http://localhost:3000.

For split deployments, configure both frontend API variables:

- `NEXT_PUBLIC_API_URL`: public browser URL for the FastAPI service.
- `SERVER_API_URL`: server-side URL used by Next.js server components. In Docker compose this is `http://backend:8000`; in hosted deployments it is usually the public backend URL.

## Hosted deployment notes

- Backend services must run from the `backend` directory and install `backend/requirements.txt`.
- Frontend services must run from the `frontend` directory and run `npm install && npm run build && npm run start`.
- A sample Render blueprint is provided in `render.yaml`.
