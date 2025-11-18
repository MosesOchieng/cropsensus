# 🚀 Sentinel Hub Quick Start

## Fast Setup (5 minutes)

### 1. Get Sentinel Hub Account
1. Go to: https://www.sentinel-hub.com/
2. Sign up (free account available)
3. Get credentials:
   - Go to: https://www.sentinel-hub.com/develop/api/
   - Create OAuth client → Get Client ID & Secret
   - Create Instance → Get Instance ID

### 2. Install Package
```bash
source venv/bin/activate
pip install sentinelhub
```

### 3. Configure .env
```bash
# Edit .env file
SENTINELHUB_CLIENT_ID=your_client_id
SENTINELHUB_CLIENT_SECRET=your_client_secret
SENTINELHUB_INSTANCE_ID=your_instance_id
```

### 4. Test Connection
```bash
python test_sentinel.py
```

If you see "✅ SUCCESS!" - you're ready!

### 5. Use It
```bash
# Start server
python run.py

# Test crop detection
curl -X POST "http://localhost:8000/api/v1/detect" \
  -H "Content-Type: application/json" \
  -d '{
    "latitude": -1.286389,
    "longitude": 36.817223,
    "field_size_meters": 1000
  }'
```

That's it! 🎉

## Where to Get Credentials

### Client ID & Secret:
https://www.sentinel-hub.com/develop/api/ → OAuth clients

### Instance ID:
https://apps.sentinel-hub.com/dashboard/#/account/settings → Instances

## Need Help?

See full guide: `SENTINEL_SETUP.md`

