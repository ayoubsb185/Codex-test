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
