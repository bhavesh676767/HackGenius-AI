# HackGenius AI

HackGenius AI is an intelligent hackathon idea generator platform that uses AI, RAG architecture, and real-time trend analysis to help users create award-winning projects.

## Tech Stack

- **Frontend:** Next.js 14, TypeScript, Tailwind CSS
- **Backend:** FastAPI, Python 3.11
- **Database:** PostgreSQL
- **Vector DB:** Pinecone
- **AI:** OpenAI GPT-4

## Prerequisites

- Docker & Docker Compose
- Node.js 18+ (for local frontend dev)
- Python 3.11+ (for local backend dev)

## Getting Started

### 1. Environment Setup

Copy the example environment file:

```bash
cp .env.example .env
```

Fill in your API keys (OpenAI, Pinecone) in `.env`.

### 2. Run with Docker (Recommended)

Start the entire stack:

```bash
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

### 3. Manual Development

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## Project Structure

- `frontend/`: Next.js application
- `backend/`: FastAPI application
- `shared/`: Shared resources
