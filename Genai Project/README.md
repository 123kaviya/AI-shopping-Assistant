# AI Shopping Assistant

Production-style capstone web application demonstrating GenAI architecture patterns:
- Conversational shopping assistant
- Real-time recommendations and streaming responses
- Product and user interaction data model
- Extensible backend for RAG, agents, and tool workflows

## Monorepo Structure

- `frontend/`: Next.js web app
- `backend/`: FastAPI application and AI orchestration services
- `data/`: SQL migrations and seed scripts
- `infra/`: Docker and infrastructure assets
- `.github/workflows/`: CI pipeline
- `docs/`: architecture and demo planning

## Quick Start (Local)

1. Copy `.env.example` to `.env` and fill secrets.
2. Start infrastructure:
   - `docker compose up -d postgres redis`
3. Start backend:
   - `cd backend`
   - `python -m venv .venv`
   - `.venv\\Scripts\\activate`
   - `pip install -r requirements.txt`
   - `uvicorn app.main:app --reload --port 8000`
4. Start frontend:
   - `cd frontend`
   - `npm install`
   - `npm run dev`

## Docker Full Stack

Run all services:

```bash
docker compose up --build
```

## Roadmap

- Add retrieval pipeline (`app/services/retrieval.py`) with pgvector or external vector DB
- Add tool-calling agent flows for live price APIs
- Add event queues for asynchronous price-tracking workflows
- Add full auth (JWT + refresh + OAuth)
- Add evaluation harness and prompt regression tests
