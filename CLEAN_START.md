# Clean Start Guide

## ✅ Everything Stopped

All processes have been stopped. Let's start fresh!

## 🚀 Clean Start - Step by Step

### Step 1: Fix Dependencies (One Time)

```bash
cd backend
source venv/bin/activate

# Fix huggingface_hub compatibility
pip install "huggingface_hub<0.20" --force-reinstall

# Upgrade other packages
pip install --upgrade sqlalchemy==2.0.36 alembic==1.13.2
```

**Time**: 2-3 minutes

### Step 2: Start Backend (Terminal 1)

```bash
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload
```

**Wait for**: `Uvicorn running on http://0.0.0.0:8000`

### Step 3: Start Frontend (Terminal 2 - NEW TERMINAL)

```bash
cd frontend
npm run dev
```

**Wait for**: `Local: http://localhost:3000`

### Step 4: Open Browser

Go to: **http://localhost:3000**

### Step 5: Download Test Data (Terminal 3 - NEW TERMINAL)

```bash
cd backend
source venv/bin/activate
python scripts/download_quick_test.py
```

**Time**: 5-10 minutes

## 📋 Quick Checklist

- [ ] Backend dependencies fixed
- [ ] Backend running (Terminal 1)
- [ ] Frontend running (Terminal 2)
- [ ] Browser opens http://localhost:3000
- [ ] Test data downloaded (Terminal 3)

## ⚠️ Important

- **Keep Terminal 1 and 2 running** (backend + frontend)
- **Terminal 3** is just for downloading data (can close after)
- **Ollama must be running**: `ollama serve` (check with `ollama list`)

## 🐛 If Something Fails

1. **Backend error**: Check Terminal 1 for error messages
2. **Frontend error**: Check Terminal 2 for error messages
3. **Port in use**: Kill process: `lsof -ti:3000 | xargs kill -9`
4. **Import errors**: Run Step 1 again

## 🎯 Success Looks Like

- Terminal 1: `Uvicorn running on http://0.0.0.0:8000`
- Terminal 2: `Local: http://localhost:3000`
- Browser: Frontend loads with search interface
- Can make queries and see results

Let's start fresh! 🚀

