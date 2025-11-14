# Quick Fix for SQLAlchemy Error

## The Problem
SQLAlchemy version compatibility issue with Python 3.10.

## Quick Fix (Run This)

```bash
cd backend
source venv/bin/activate
pip install --upgrade sqlalchemy==2.0.36 alembic==1.13.2
```

## Alternative: Reinstall Dependencies

If that doesn't work:

```bash
cd backend
source venv/bin/activate
pip uninstall sqlalchemy alembic -y
pip install sqlalchemy==2.0.36 alembic==1.13.2
```

## Why Commands Are Slow

1. **pip install** downloads packages (can take time)
2. **Database operations** can be slow on first run
3. **PubMed API** has rate limits (3 req/sec)

## After Fixing

Try the quick test script:
```bash
python scripts/download_quick_test.py
```

This should work much faster once SQLAlchemy is fixed.

