# AI Medical Research Assistant

An AI-powered medical research assistant that downloads, indexes, and analyzes PubMed data to answer natural-language queries, identify KOLs, and track emerging trends.

## Features

- 🔍 Natural language query interface
- 📊 KOL (Key Opinion Leader) identification and ranking
- 📈 Trend analysis for drugs and biomarkers
- 🔬 PubMed data indexing with semantic search
- 📝 Google Sheets integration for results export
- 🤖 Open-source LLM integration (Llama/Mistral via Ollama)
- 🔎 Perplexity API integration for real-time context
- 📚 **Multi-source search** (PubMed, Google Scholar, Cochrane Library)
- 💡 **Medical terminology explanation** - Understand complex terms
- 📖 **Abstract simplification** - Make research accessible
- 🎯 **Conference discovery** - Find relevant medical conferences
- 📚 **Resource recommendations** - Books, courses, journals, online resources

## Tech Stack

- **Backend**: FastAPI (Python)
- **LLM**: Ollama (Llama 2/3, Mistral 7B)
- **Embeddings**: sentence-transformers
- **Vector DB**: FAISS
- **Frontend**: Next.js + TypeScript
- **Database**: SQLite/PostgreSQL

## Setup

### Prerequisites

1. Install Ollama: https://ollama.ai
2. Pull a model: `ollama pull mistral` or `ollama pull llama2`
3. Python 3.9+
4. Node.js 18+

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
python -m uvicorn main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
cp .env.example .env.local
# Edit .env.local with API URL
npm run dev
```

## Environment Variables

See `.env.example` files in backend and frontend directories.

## Usage

1. Start Ollama: `ollama serve`
2. Start backend: `cd backend && uvicorn main:app --reload`
3. Start frontend: `cd frontend && npm run dev`
4. Access UI at http://localhost:3000

## Data Pipeline

1. Download PubMed data (baseline + incremental)
2. Parse and extract metadata
3. Generate embeddings
4. Index in FAISS
5. Query via RAG pipeline

## API Endpoints

- `POST /api/query` - Natural language query
- `GET /api/kols` - Get KOLs by topic
- `GET /api/trends` - Get research trends
- `POST /api/export-to-sheets` - Export to Google Sheets

