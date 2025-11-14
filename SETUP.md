# Setup Guide

## Prerequisites

1. **Python 3.9+** - [Download](https://www.python.org/downloads/)
2. **Node.js 18+** - [Download](https://nodejs.org/)
3. **Ollama** - [Install](https://ollama.ai)
4. **Perplexity API Key** (optional but recommended)

## Step 1: Install Ollama and Pull a Model

```bash
# Install Ollama (if not already installed)
# macOS: brew install ollama
# Linux: curl -fsSL https://ollama.ai/install.sh | sh
# Windows: Download from https://ollama.ai

# Start Ollama service
ollama serve

# In another terminal, pull a model
ollama pull mistral
# OR
ollama pull llama2
# OR
ollama pull llama3
```

## Step 2: Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env file with your settings:
# - OLLAMA_MODEL (mistral, llama2, or llama3)
# - PERPLEXITY_API_KEY (if you have one)
# - GOOGLE_SHEETS_CREDENTIALS_PATH (if using Google Sheets)
```

### Google Sheets Setup (Optional)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable Google Sheets API and Google Drive API
4. Create credentials (Service Account)
5. Download JSON key file
6. Place it in `backend/credentials/google_sheets_credentials.json`
7. Share your Google Sheet with the service account email

## Step 3: Initialize Database

```bash
cd backend

# The database will be created automatically on first run
# But you can also run:
python -c "from database import init_db; init_db()"
```

## Step 4: Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local file
cp .env.example .env.local

# Edit .env.local:
# NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Step 5: Run the Application

### Terminal 1: Start Ollama (if not running)
```bash
ollama serve
```

### Terminal 2: Start Backend
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python -m uvicorn main:app --reload
```

### Terminal 3: Start Frontend
```bash
cd frontend
npm run dev
```

## Step 6: Initial Data Download

Before you can query, you need to download some PubMed data:

```bash
# Option 1: Use the API endpoint
curl -X POST "http://localhost:8000/api/update-data?topic=Multiple%20Sclerosis&max_results=100&days_back=365"

# Option 2: Use Python script (create a simple script)
python backend/scripts/download_data.py --topic "Multiple Sclerosis" --max-results 100
```

Or use the frontend to trigger data updates (you may want to add this feature).

## Testing

1. Open http://localhost:3000 in your browser
2. Try a query like: "What's new in Multiple Sclerosis research?"
3. Check the KOLs tab to see top researchers
4. Export results to Google Sheets

## Troubleshooting

### Ollama Connection Error
- Make sure Ollama is running: `ollama serve`
- Check OLLAMA_BASE_URL in .env (default: http://localhost:11434)
- Test: `curl http://localhost:11434/api/tags`

### Perplexity API Error
- Perplexity API is optional - the system works without it
- If you have a key, make sure it's set in .env
- Check API limits and billing

### Google Sheets Export Fails
- Make sure credentials file exists and path is correct
- Share the Google Sheet with the service account email
- Check that Google Sheets API is enabled

### No Results in Query
- Make sure you've downloaded data first
- Check that embeddings were generated (check FAISS index stats)
- Try a broader query

### Database Errors
- Make sure SQLite has write permissions
- Check database path in .env
- Try deleting the database file and reinitializing

## Next Steps

1. Download more data for your research area
2. Fine-tune the embedding model for medical texts
3. Add more filters and search capabilities
4. Implement incremental updates (scheduled jobs)
5. Add more visualization features

