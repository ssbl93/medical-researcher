# Frontend Connection Refused - Fix

## The Problem
`ERR_CONNECTION_REFUSED` means the frontend server is not running.

## Solution: Start the Frontend

**In a terminal, run:**
```bash
cd frontend
npm run dev
```

**Wait for this message:**
```
▲ Next.js 14.0.4
- Local:        http://localhost:3000

✓ Ready in X.Xs
```

**Then open:** http://localhost:3000

## Keep the Terminal Open!

⚠️ **Important**: The terminal running `npm run dev` must stay open. If you close it, the frontend stops.

## If It Still Doesn't Work

1. **Check for errors** in the terminal output
2. **Make sure you're in the frontend directory**: `cd frontend`
3. **Try rebuilding**:
   ```bash
   cd frontend
   rm -rf .next
   npm run dev
   ```

## Quick Check

Run this to see if frontend is running:
```bash
lsof -ti:3000 && echo "✅ Running" || echo "❌ Not running"
```

