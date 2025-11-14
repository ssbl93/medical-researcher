# Why Things Are Taking So Long

## Main Bottlenecks

### 1. **PubMed API Rate Limits** (Biggest Issue)
- **Limit**: 3 requests per second
- **Impact**: Downloading 4,800 papers = ~1,600 seconds = **~27 minutes minimum**
- **Reality**: With network delays, can take **1-2 hours**

### 2. **pip Installations**
- Downloading packages from PyPI
- Compiling C extensions (SQLAlchemy, FAISS, numpy)
- **Time**: 5-15 minutes depending on internet speed

### 3. **Embedding Generation**
- Generating embeddings for thousands of papers
- Uses sentence-transformers model (downloads on first use)
- **Time**: ~1-2 seconds per paper = hours for thousands

### 4. **Database Operations**
- Writing thousands of records
- Indexing and commits
- **Time**: Usually fast, but can slow with large batches

## Solutions to Speed Things Up

### Option 1: Download Less Data (Recommended)
```bash
# Test with just 3 topics (5-10 minutes)
python scripts/download_quick_test.py

# Or download 50 papers per topic instead of 200
python scripts/download_all_therapeutic_areas.py --max-results-per-topic 50
```

### Option 2: Download in Batches
```bash
# Download 5 topics at a time
python scripts/download_all_therapeutic_areas.py \
  --topics "Multiple Sclerosis" "Alzheimer's Disease" "Breast Cancer" "Diabetes" "Heart Failure" \
  --max-results-per-topic 100
```

### Option 3: Skip Embeddings Initially
Modify the script to skip embeddings, generate them later:
```bash
# Download data first, embeddings later
python scripts/download_all_therapeutic_areas.py --max-results-per-topic 200 --no-embeddings
```

### Option 4: Run in Background
Let it run overnight:
```bash
nohup python scripts/download_all_therapeutic_areas.py --max-results-per-topic 200 > download.log 2>&1 &
tail -f download.log  # Watch progress
```

## Recommended Approach

**Start Small, Scale Up:**

1. **First**: Test with quick script (5-10 min)
   ```bash
   python scripts/download_quick_test.py
   ```

2. **Then**: Download 5-10 important topics (30-60 min)
   ```bash
   python scripts/download_all_therapeutic_areas.py \
     --topics "Multiple Sclerosis" "Alzheimer's Disease" "Breast Cancer" "COVID-19" "Diabetes" \
     --max-results-per-topic 100
   ```

3. **Finally**: Add more topics as needed

## Time Estimates

| Action | Papers | Time |
|--------|--------|------|
| Quick test (3 topics) | ~150 | 5-10 min |
| 10 topics × 100 papers | ~1,000 | 30-60 min |
| 24 topics × 50 papers | ~1,200 | 45-90 min |
| 24 topics × 200 papers | ~4,800 | 2-4 hours |

## Why You Can't Go Faster

- **PubMed API**: Hard limit of 3 req/sec (can't change)
- **Network**: Depends on your internet speed
- **Processing**: Embeddings are CPU-intensive

## Best Practice

**Don't download everything at once!** Start with topics you actually need, then add more later. The system works fine with just a few hundred papers for testing.

