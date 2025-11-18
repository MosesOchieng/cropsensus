# How to Access CROPSENSUS Web Interface

## Server is Running! 🎉

Your CROPSENSUS API is running at: **http://localhost:8000**

## Access Points

### 1. **Welcome Page** (Homepage)
**URL:** http://localhost:8000/

This is the main entry point with a beautiful welcome page showing:
- System overview
- Quick links to documentation
- Feature highlights
- Status information

### 2. **Interactive API Documentation** (Swagger UI)
**URL:** http://localhost:8000/docs

This is the **best place to test the API**. It provides:
- Interactive API explorer
- Try-it-out functionality
- Request/response examples
- Schema documentation

**How to use:**
1. Click on any endpoint (e.g., `/api/v1/detect`)
2. Click "Try it out"
3. Enter your parameters
4. Click "Execute"
5. See the response!

### 3. **Alternative Documentation** (ReDoc)
**URL:** http://localhost:8000/redoc

Clean, readable API documentation in a different format.

### 4. **API Root Endpoint**
**URL:** http://localhost:8000/api/v1/

Returns JSON with welcome message and status.

### 5. **Health Check**
**URL:** http://localhost:8000/api/v1/health

Check if the API is running correctly.

## Quick Access Guide

### From Your Browser:
1. Open your web browser
2. Go to: **http://localhost:8000**
3. You'll see the welcome page
4. Click on "API Documentation" to test endpoints

### From Command Line:
```bash
# Check if server is running
curl http://localhost:8000/api/v1/health

# Access root endpoint
curl http://localhost:8000/api/v1/
```

## Testing the API

### Example: Detect Crop Type
1. Go to http://localhost:8000/docs
2. Find `POST /api/v1/detect`
3. Click "Try it out"
4. Enter:
   ```json
   {
     "latitude": -1.286389,
     "longitude": 36.817223,
     "field_size_meters": 1000
   }
   ```
5. Click "Execute"

### Example: Check Crop Health
1. Find `POST /api/v1/health` in the docs
2. Click "Try it out"
3. Enter coordinates
4. Execute to see health assessment

## Troubleshooting

### If you can't access the webpage:
1. **Check if server is running:**
   ```bash
   source venv/bin/activate
   python run.py
   ```

2. **Check the port:**
   - Default: http://localhost:8000
   - Check logs for the actual port

3. **Access from another device:**
   - Use your machine's IP address instead of localhost
   - Example: http://192.168.1.100:8000
   - Make sure firewall allows port 8000

4. **Check server logs:**
   - Look for "Application startup complete"
   - Look for "Uvicorn running on http://0.0.0.0:8000"

## Public Access (Optional)

To access from other devices on your network:
1. Find your IP address:
   ```bash
   hostname -I  # Linux
   ipconfig     # Windows
   ```
2. Access from other device:
   ```
   http://YOUR_IP_ADDRESS:8000
   ```

**Note:** In production, use proper security (HTTPS, authentication, etc.)

