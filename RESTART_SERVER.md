# How to Restart the Server

Your server is running the old code. You need to restart it to see the new welcome page.

## Steps to Restart:

1. **Stop the current server:**
   - Press `CTRL+C` in the terminal where the server is running

2. **Restart the server:**
   ```bash
   source venv/bin/activate
   python run.py
   ```

3. **Or use uvicorn directly:**
   ```bash
   source venv/bin/activate
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

## After Restart:

1. Go to: **http://localhost:8000**
2. You should now see the beautiful welcome page instead of a redirect
3. The page will show:
   - System overview
   - Quick links to documentation
   - Feature highlights
   - Status information

## Current Status:

Looking at your logs:
- ✅ Server is running on port 8000
- ✅ `/docs` endpoint works (200 OK)
- ✅ `/api/v1/` endpoint works (200 OK)
- ⚠️ Root `/` is still redirecting (needs restart)

## Quick Restart Command:

```bash
# Press CTRL+C to stop, then:
cd "/home/kali/Crop Sensus"
source venv/bin/activate
python run.py
```

The `--reload` flag in uvicorn will automatically reload when you change files, but you still need to restart once to load the new code.

