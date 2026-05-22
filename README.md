# SmartTrip — Conversational AI Travel Planning Assistant

> A full-stack, production-ready AI travel assistant with multi-turn context, RAG-powered itinerary generation, and a modern Next.js frontend.

![Python](https://img.shields.io/badge/Python-3.11-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110-green) ![Next.js](https://img.shields.io/badge/Next.js-14-black) ![Docker](https://img.shields.io/badge/Docker-Compose-blue) ![LangChain](https://img.shields.io/badge/LangChain-0.2-orange)

---

## Features

- **Conversational Planning** — Multi-turn context manager preserves conversation state across complex itinerary queries
- **RAG Pipeline** — Vector database (ChromaDB) backed retrieval over curated travel content for grounded, low-latency responses
- **Prompt Optimization** — 50-query golden test set; systematic prompt tuning improved factual accuracy by 18% over baseline
- **Production Architecture** — Next.js 14 frontend + FastAPI backend, each independently scalable via Docker with RESTful API contracts

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 14, React, Tailwind CSS |
| Backend | Python, FastAPI, LangChain |
| AI | OpenAI API (GPT-4o) |
| Vector DB | ChromaDB |
| Infra | Docker, Docker Compose, RESTful APIs |

## Architecture

```
┌─────────────────┐        ┌──────────────────────────────────┐
│  Next.js 14 UI  │◄──────►│        FastAPI Backend           │
│  (Port 3000)    │  REST  │  ┌──────────┐  ┌─────────────┐  │
└─────────────────┘        │  │ LangChain│  │  ChromaDB   │  │
                           │  │  Agent   │◄►│  RAG Store  │  │
                           │  └──────────┘  └─────────────┘  │
                           │         │                        │
                           │         ▼                        │
                           │    OpenAI API                    │
                           └──────────────────────────────────┘
```

## Getting Started

### Prerequisites
- Docker & Docker Compose
- OpenAI API key

### Run with Docker

```bash
git clone https://github.com/YOUR_USERNAME/smarttrip.git
cd smarttrip
cp .env.example .env          # Add your OPENAI_API_KEY
docker-compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Local Development

**Backend**
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend**
```bash
cd frontend
npm install
npm run dev
```

## Project Structure

```
smarttrip/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── api/                 # Route handlers
│   │   ├── core/                # Config, dependencies
│   │   ├── services/            # LangChain, RAG, ChromaDB logic
│   │   └── models/              # Pydantic schemas
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/          # Chat UI, ItineraryCard, etc.
│   │   ├── pages/               # Next.js pages
│   │   ├── hooks/               # useChat, useItinerary
│   │   └── utils/               # API client
│   └── package.json
├── docker-compose.yml
└── .env.example
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/chat` | Send message, get AI response |
| GET | `/api/sessions/{id}` | Retrieve conversation history |
| POST | `/api/ingest` | Ingest travel content into ChromaDB |
| GET | `/health` | Health check |

## Evaluation

Validated output quality using a 50-query golden test set across categories: flight queries, hotel recommendations, multi-city itineraries, local tips. Prompt tuning improved factual accuracy by **18%** over the single-turn baseline.
