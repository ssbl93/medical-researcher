# Frontend Not Loading - Fix

## Why It's Not Opening Automatically

**Next.js doesn't auto-open browsers by default.** I've updated `package.json` to add `--open` flag, but you need to restart.

## Quick Fix

### Option 1: Restart Frontend (Recommended)

1. **Stop current frontend** (if running):
   ```bash
   pkill -f "next dev"
   ```

2. **Start fresh**:
   ```bash
   cd frontend
   npm run dev
   ```
   
   Now it will **automatically open** http://localhost:3000 in your browser!

### Option 2: Manual Open

If auto-open doesn't work, just manually open:
- **http://localhost:3000** in your browser

### Option 3: Check for Errors

If frontend still doesn't load:

```bash
cd frontend
rm -rf .next
npm run dev
```

This rebuilds everything from scratch.

## What to Look For

When you run `npm run dev`, you should see:
```
▲ Next.js 14.0.4
- Local:        http://localhost:3000
✓ Ready in 2.3s
```

Then the browser should open automatically (with the `--open` flag).

## If Still Not Working

1. Check terminal for error messages
2. Make sure port 3000 is free: `lsof -ti:3000`
3. Try different port: `npm run dev -- -p 3001`

