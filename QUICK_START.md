# Quick Start Guide - Final Steps

## ✅ What's Already Done

- ✅ Project structure created
- ✅ All code written (backend + frontend)
- ✅ Ollama installed with Mistral model
- ✅ Environment files configured (.env)
- ✅ Google Sheets credentials set up
- ✅ All features implemented

## 🚀 What's Left to Do

### Step 1: Install Backend Dependencies

```bash
cd backend

# Create virtual environment (if not exists)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies

```bash
cd frontend

# Install Node.js dependencies
npm install
```

### Step 3: Start Ollama (if not running)

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# If not running, start it:
brew services start ollama
# OR
ollama serve
```

### Step 4: Start Backend Server

```bash
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload
```

The backend will be available at: http://localhost:8000

### Step 5: Start Frontend Server

Open a new terminal:

```bash
cd frontend
npm run dev
```

The frontend will be available at: http://localhost:3000

### Step 6: Download Initial Data

In a new terminal or via API:

```bash
cd backend
source venv/bin/activate
python scripts/download_data.py --topic "Multiple Sclerosis" --max-results 100
```

Or use the API:
```bash
curl -X POST "http://localhost:8000/api/update-data?topic=Multiple%20Sclerosis&max_results=100&days_back=365"
```

### Step 7: Test the System

1. Open http://localhost:3000 in your browser
2. Try a query like: "What's new in Multiple Sclerosis research?"
3. Check the KOLs tab
4. Try exporting to Google Sheets

## 📋 Complete Setup Checklist

- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] Frontend dependencies installed (`npm install`)
- [ ] Ollama service running
- [ ] Backend server running (port 8000)
- [ ] Frontend server running (port 3000)
- [ ] Initial data downloaded
- [ ] Google Sheet shared with service account
- [ ] Test query works
- [ ] Export to Google Sheets works

## 🐛 Troubleshooting

### Backend won't start
- Check if port 8000 is available
- Verify Python dependencies are installed
- Check `.env` file exists and is configured

### Frontend won't start
- Check if port 3000 is available
- Verify Node.js dependencies are installed
- Check `.env.local` file exists

### Ollama connection error
- Make sure Ollama is running: `ollama serve`
- Check `OLLAMA_BASE_URL` in `.env`
- Test: `curl http://localhost:11434/api/tags`

### No results in queries
- Make sure you've downloaded data first
- Check database has papers: `sqlite3 backend/medical_research.db "SELECT COUNT(*) FROM papers;"`
- Verify embeddings were generated

### Google Sheets export fails
- Verify credentials file exists: `ls backend/credentials/google_sheets_credentials.json`
- Check Google Sheet is shared with service account email
- Verify API is enabled in Google Cloud Console

## 🎉 You're Ready!

Once all steps are complete, you'll have a fully functional AI medical research assistant!

