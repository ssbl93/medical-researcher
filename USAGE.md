# Usage Guide

## Quick Start

1. **Start Ollama** (if not already running):
   ```bash
   ollama serve
   ```

2. **Start Backend**:
   ```bash
   cd backend
   source venv/bin/activate
   python -m uvicorn main:app --reload
   ```

3. **Start Frontend**:
   ```bash
   cd frontend
   npm run dev
   ```

4. **Download Initial Data**:
   ```bash
   cd backend
   python scripts/download_data.py --topic "Multiple Sclerosis" --max-results 100
   ```

5. **Open Browser**: http://localhost:3000

## Using the Application

### Query Interface

1. Enter a natural language query, for example:
   - "What's new in Multiple Sclerosis research?"
   - "Who are the top researchers in Alzheimer's disease?"
   - "What are the emerging biomarkers for cancer?"

2. Optionally enable Perplexity API for real-time information

3. Click "Search" to get AI-generated answers with citations

4. Export results to Google Sheets if configured

### KOLs Tab

- View ranked list of Key Opinion Leaders
- Filter by research topic
- See h-index, publication count, and citations
- Access contact information (emails)

### Papers Tab

- Search papers by keyword or topic
- Filter by date range
- View abstracts and metadata

## API Usage

### Query Endpoint

```bash
curl -X POST "http://localhost:8000/api/query" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the latest treatments for Multiple Sclerosis?",
    "use_perplexity": false,
    "max_results": 10
  }'
```

### Get KOLs

```bash
curl "http://localhost:8000/api/kols?topic=Multiple%20Sclerosis&min_h_index=10&limit=50"
```

### Update Data

```bash
curl -X POST "http://localhost:8000/api/update-data?topic=Multiple%20Sclerosis&max_results=500&days_back=365"
```

### Get Stats

```bash
curl "http://localhost:8000/api/stats"
```

## Example Queries

### Research Trends
- "What are the emerging trends in immunotherapy?"
- "What's new in gene therapy research?"
- "What are the latest developments in precision medicine?"

### Drug Discovery
- "What new drugs are being developed for diabetes?"
- "What are the emerging treatments for depression?"
- "What drugs are in clinical trials for cancer?"

### Biomarkers
- "What biomarkers are associated with Alzheimer's disease?"
- "What are the diagnostic biomarkers for Multiple Sclerosis?"
- "What predictive biomarkers exist for cancer treatment?"

### KOL Identification
- "Who are the top researchers in cardiology?"
- "Find experts in neurodegenerative diseases"
- "Who publishes most on cancer immunotherapy?"

## Tips

1. **Start Small**: Download 100-500 papers initially to test
2. **Use Specific Topics**: More specific queries yield better results
3. **Enable Perplexity**: For real-time information, enable Perplexity API
4. **Regular Updates**: Run data updates weekly/monthly for fresh data
5. **Export Results**: Use Google Sheets export for sharing and analysis

## Troubleshooting

### No Results
- Make sure you've downloaded data first
- Check that embeddings were generated
- Try a broader query

### Slow Queries
- Reduce max_results
- Check Ollama is running
- Consider using a faster model

### Export Fails
- Check Google Sheets credentials
- Verify sheet is shared with service account
- Check API permissions

