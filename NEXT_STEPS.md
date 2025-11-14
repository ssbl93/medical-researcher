# Next Steps - Getting Your System Running

## ✅ What's Already Done
- ✅ All code written (backend + frontend)
- ✅ Ollama installed with Mistral model
- ✅ Node.js installed
- ✅ Frontend dependencies installed
- ✅ Environment files configured
- ✅ Google Sheets credentials set up
- ✅ Download scripts created

## 🚀 Step-by-Step Next Steps

### Step 1: Fix SQLAlchemy (If Needed)
```bash
cd backend
source venv/bin/activate
pip install --upgrade sqlalchemy==2.0.36 alembic==1.13.2
```
**Time**: 1-2 minutes

### Step 2: Install Backend Dependencies (If Not Done)
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```
**Time**: 5-15 minutes (depends on internet)

### Step 3: Download Test Data (Quick Start)
```bash
cd backend
source venv/bin/activate
python scripts/download_quick_test.py
```
**Time**: 5-10 minutes
**Downloads**: ~150 papers (3 topics)

### Step 4: Start Backend Server
Open a **new terminal**:
```bash
cd backend
source venv/bin/activate
python -m uvicorn main:app --reload
```
**Keep this running!** Backend will be at: http://localhost:8000

### Step 5: Start Frontend Server
Open **another new terminal**:
```bash
cd frontend
npm run dev
```
**Keep this running!** Frontend will be at: http://localhost:3000

### Step 6: Test the System
1. Open browser: http://localhost:3000
2. Try a query: "What's new in Multiple Sclerosis research?"
3. Check KOLs tab
4. Test export to Google Sheets

### Step 7: Download More Data (Optional)
Once everything works, download more topics:
```bash
cd backend
source venv/bin/activate

# Option A: Download 5 important topics (30-60 min)
python scripts/download_all_therapeutic_areas.py \
  --topics "Multiple Sclerosis" "Alzheimer's Disease" "Breast Cancer" "COVID-19" "Diabetes" \
  --max-results-per-topic 100

# Option B: Download all topics with fewer papers (45-90 min)
python scripts/download_all_therapeutic_areas.py --max-results-per-topic 50
```

## 📋 Quick Checklist

- [ ] SQLAlchemy upgraded
- [ ] Backend dependencies installed
- [ ] Test data downloaded (quick_test.py)
- [ ] Backend server running (port 8000)
- [ ] Frontend server running (port 3000)
- [ ] Tested a query in browser
- [ ] Google Sheet shared with service account

## 🎯 Minimum to Get Started

**Absolute minimum** (just to test):
1. Fix SQLAlchemy
2. Download quick test data
3. Start both servers
4. Test in browser

**Everything else can be added later!**

## ⚠️ Important Notes

- **Ollama must be running** (check: `ollama list`)
- **Two terminals needed** (one for backend, one for frontend)
- **Download takes time** - start with quick test first
- **Google Sheets** - share your sheet with the service account email

## 🆘 If Something Fails

1. **Backend won't start**: Check port 8000 is free, verify dependencies installed
2. **Frontend won't start**: Check port 3000 is free, verify npm install completed
3. **No query results**: Make sure you downloaded data first
4. **Ollama errors**: Make sure `ollama serve` is running

## 🎉 You're Done When...

- ✅ Can access http://localhost:3000
- ✅ Can make a query and get results
- ✅ Can see KOLs in the dashboard
- ✅ Can export to Google Sheets

Then you can gradually add more data as needed!

