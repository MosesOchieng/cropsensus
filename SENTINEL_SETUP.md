# 🛰️ Sentinel Hub API Setup Guide

## Overview

CROPSENSUS uses **Sentinel Hub API** to fetch Sentinel-2 satellite imagery for crop detection and health monitoring. This guide will help you set it up.

---

## Step 1: Get Sentinel Hub Account

### 1.1 Create Account
1. Go to: https://www.sentinel-hub.com/
2. Click **"Sign Up"** or **"Create Account"**
3. Fill in your details
4. Verify your email

### 1.2 Create OAuth Client
1. Log in to Sentinel Hub
2. Go to: https://www.sentinel-hub.com/develop/api/
3. Click **"OAuth clients"** → **"Create new OAuth client"**
4. Fill in:
   - **Name**: CROPSENSUS (or any name)
   - **Redirect URI**: `https://www.sentinel-hub.com/auth/callback` (default)
   - Click **"Create"**

5. **Save your credentials:**
   - **Client ID** (copy this)
   - **Client Secret** (copy this - shown only once!)

### 1.3 Create Instance ID
1. Go to: https://apps.sentinel-hub.com/dashboard/#/account/settings
2. Click **"Instances"** → **"Create new instance"**
3. Fill in:
   - **Name**: CROPSENSUS Instance
   - **Plan**: Choose your plan (free tier available for development)
4. Click **"Create"**
5. **Copy your Instance ID**

---

## Step 2: Install Sentinel Hub Python Package

```bash
# Activate virtual environment
source venv/bin/activate

# Install sentinelhub package
pip install sentinelhub

# Or if installing all dependencies:
pip install -r requirements.txt
```

---

## Step 3: Configure CROPSENSUS

### 3.1 Add Credentials to .env File

Edit your `.env` file:

```bash
# Sentinel Hub Configuration
SENTINELHUB_CLIENT_ID=your_client_id_here
SENTINELHUB_CLIENT_SECRET=your_client_secret_here
SENTINELHUB_INSTANCE_ID=your_instance_id_here
```

**Example:**
```env
SENTINELHUB_CLIENT_ID=abc123def456
SENTINELHUB_CLIENT_SECRET=xyz789uvw012
SENTINELHUB_INSTANCE_ID=12345678-1234-1234-1234-123456789012
```

### 3.2 Verify Configuration

```bash
source venv/bin/activate
python -c "from config import settings; print('Client ID:', settings.SENTINELHUB_CLIENT_ID[:10] + '...' if settings.SENTINELHUB_CLIENT_ID else 'Not set')"
```

---

## Step 4: Test Sentinel Hub Connection

### 4.1 Quick Test Script

Create `test_sentinel.py`:

```python
from sentinelhub import SHConfig, BBox, CRS as SHCRS, DataCollection
from sentinelhub import SentinelHubRequest, MimeType
from datetime import datetime, timedelta
from config import settings

# Setup config
config = SHConfig()
config.sh_client_id = settings.SENTINELHUB_CLIENT_ID
config.sh_client_secret = settings.SENTINELHUB_CLIENT_SECRET
config.instance_id = settings.SENTINELHUB_INSTANCE_ID

# Test location (Nairobi, Kenya)
bbox = BBox(bbox=[36.7, -1.4, 36.9, -1.2], crs=SHCRS.WGS84)

# Test request
evalscript = """
//VERSION=3
function setup() {
    return {
        input: [{
            bands: ["B02", "B03", "B04", "B08"],
            units: "DN"
        }],
        output: {
            bands: 4,
            sampleType: "UINT16"
        }
    };
}
function evaluatePixel(sample) {
    return [sample.B02, sample.B03, sample.B04, sample.B08];
}
"""

end_date = datetime.now()
start_date = end_date - timedelta(days=30)

request = SentinelHubRequest(
    evalscript=evalscript,
    input_data=[
        SentinelHubRequest.input_data(
            data_collection=DataCollection.SENTINEL2_L2A,
            time_interval=(start_date, end_date)
        )
    ],
    responses=[
        SentinelHubRequest.output_response("default", MimeType.TIFF)
    ],
    bbox=bbox,
    size=[256, 256],
    config=config
)

print("🔄 Fetching Sentinel-2 data...")
data = request.get_data()[0]
print(f"✅ Success! Received data shape: {data.shape}")
print(f"   Bands: Blue, Green, Red, NIR")
```

Run:
```bash
source venv/bin/activate
python test_sentinel.py
```

---

## Step 5: How CROPSENSUS Uses Sentinel Hub

### 5.1 Automatic Integration

Once configured, CROPSENSUS automatically uses Sentinel Hub when you call:

**Crop Detection:**
```bash
POST /api/v1/detect
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

**What happens:**
1. System fetches latest Sentinel-2 imagery for coordinates
2. Extracts spectral bands (Blue, Green, Red, NIR, SWIR1, SWIR2)
3. Passes to AI model for crop classification
4. Returns crop type and confidence

**Health Assessment:**
```bash
POST /api/v1/health
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

**What happens:**
1. Fetches Sentinel-2 imagery
2. Calculates NDVI from Red and NIR bands
3. Calculates EVI if Blue band available
4. Generates health map
5. Returns health statistics

---

## Step 6: Sentinel-2 Bands Used

CROPSENSUS uses these Sentinel-2 bands:

| Band | Wavelength | Use |
|------|------------|-----|
| **B02** (Blue) | 490 nm | EVI calculation, visual |
| **B03** (Green) | 560 nm | Visual representation |
| **B04** (Red) | 665 nm | NDVI, EVI calculation |
| **B08** (NIR) | 842 nm | NDVI, EVI, crop health |
| **B11** (SWIR1) | 1610 nm | NDWI, soil moisture |
| **B12** (SWIR2) | 2190 nm | Additional analysis |

### Spectral Calculations:

**NDVI:**
```
NDVI = (NIR - Red) / (NIR + Red)
= (B08 - B04) / (B08 + B04)
```

**EVI:**
```
EVI = 2.5 * (NIR - Red) / (NIR + 6*Red - 7.5*Blue + 1)
= 2.5 * (B08 - B04) / (B08 + 6*B04 - 7.5*B02 + 1)
```

---

## Step 7: Configuration Options

### 7.1 Cloud Coverage Filter

Default: Maximum 10% cloud coverage

You can adjust in `config/settings.py`:
```python
MIN_CLOUD_COVERAGE: float = 0.1  # 10% max cloud
```

### 7.2 Resolution

Default: 10 meters (Sentinel-2 native resolution)

Can be adjusted in `config/settings.py`:
```python
SENTINEL_RESOLUTION: int = 10  # meters
```

### 7.3 Time Window

Default: Last 30 days of imagery

Can be adjusted in `satellite_processor.py`:
```python
days_back: int = 30  # Days to search back
```

---

## Step 8: Troubleshooting

### Issue: "Sentinel Hub credentials not configured"

**Solution:**
1. Check `.env` file exists
2. Verify credentials are set:
   ```bash
   grep SENTINELHUB .env
   ```
3. Restart the server after adding credentials

### Issue: "Authentication failed"

**Solution:**
1. Verify Client ID and Secret are correct
2. Check Instance ID is correct
3. Verify account is active
4. Check quota/credits available

### Issue: "No imagery found"

**Solution:**
1. Check date range (try wider range)
2. Increase cloud coverage tolerance
3. Verify coordinates are valid
4. Check if area has Sentinel-2 coverage

### Issue: "Package not found"

**Solution:**
```bash
source venv/bin/activate
pip install sentinelhub
```

---

## Step 9: API Limits and Pricing

### Free Tier:
- Limited requests per month
- Good for development and testing
- Check: https://www.sentinel-hub.com/pricing/

### Production:
- Pay-per-use or subscription plans
- Higher request limits
- Priority processing

### Best Practices:
- Cache imagery requests
- Batch process multiple fields
- Use appropriate image sizes (512x512 is default)
- Filter by cloud coverage to reduce requests

---

## Step 10: Advanced Configuration

### Custom Eval Scripts

You can modify the evalscript in `satellite_processor.py` to:
- Request different bands
- Apply preprocessing
- Calculate custom indices

Example for NDVI directly:
```javascript
//VERSION=3
function setup() {
    return {
        input: [{
            bands: ["B04", "B08"],
            units: "DN"
        }],
        output: {
            bands: 1,
            sampleType: "FLOAT32"
        }
    };
}
function evaluatePixel(sample) {
    let ndvi = (sample.B08 - sample.B04) / (sample.B08 + sample.B04);
    return [ndvi];
}
```

---

## Quick Reference

### Environment Variables:
```env
SENTINELHUB_CLIENT_ID=your_client_id
SENTINELHUB_CLIENT_SECRET=your_client_secret
SENTINELHUB_INSTANCE_ID=your_instance_id
```

### Test Connection:
```python
from config import settings
from src.processing.satellite_processor import SatelliteProcessor

processor = SatelliteProcessor()
if processor.sentinel_config:
    print("✅ Sentinel Hub configured")
else:
    print("❌ Sentinel Hub not configured")
```

### API Endpoints Using Sentinel:
- `POST /api/v1/detect` - Crop detection
- `POST /api/v1/health` - Health assessment

---

## Next Steps

1. ✅ Get Sentinel Hub account
2. ✅ Install sentinelhub package
3. ✅ Add credentials to .env
4. ✅ Test connection
5. ✅ Start using crop detection endpoints

Your CROPSENSUS system is now ready to use Sentinel-2 satellite imagery! 🛰️🌾

