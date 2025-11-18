# 🗺️ Mapping Guide: How to View Satellite Mapping and Crop Health

## Quick Access to Maps

### 1. **Interactive Map View** (NEW!)
**URL:** http://localhost:8000/api/v1/visualization/map-view

**What it shows:**
- 🌍 Interactive map with all detected fields
- 🟢 Green markers = Healthy crops
- 🟡 Yellow markers = Moderate health
- 🔴 Red markers = Stressed crops
- ⚫ Gray markers = Unknown status

**Features:**
- Click markers for details (crop type, confidence, health)
- Zoom and pan to explore
- Legend showing health status colors

**Parameters:**
```
?min_lat=-1.5&max_lat=-1.0&min_lon=36.5&max_lon=37.0
```

### 2. **Health Heatmap** (NEW!)
**URL:** http://localhost:8000/api/v1/visualization/health-heatmap

**What it shows:**
- 🔥 Heatmap overlay showing NDVI values
- Red areas = Low vegetation (stressed)
- Yellow areas = Moderate vegetation
- Green areas = Healthy vegetation

---

## How the Complete System Works

### Workflow: Satellite → AI → Health → Map

```
1. 📡 SATELLITE IMAGERY
   ↓
   - Sentinel-2 captures multispectral images
   - Bands: Red, Green, Blue, NIR, SWIR
   - GPS coordinates identify field location
   
2. 🤖 AI CROP CLASSIFICATION
   ↓
   - Spectral signatures analyzed
   - ML model identifies crop type
   - Confidence score calculated
   - Example: "87% maize, 8% wheat, 5% beans"
   
3. 🌿 COMPUTER VISION HEALTH ASSESSMENT
   ↓
   - NDVI calculated for every pixel
   - EVI for dense vegetation
   - Health map generated:
     * Healthy (>0.6 NDVI)
     * Moderate (0.3-0.6 NDVI)
     * Stressed (<0.3 NDVI)
   
4. 🗺️ MAPPING & VISUALIZATION
   ↓
   - Fields plotted on interactive map
   - Colors indicate health status
   - Click for detailed information
   - Regional aggregation available
```

---

## Step-by-Step: How to Use

### Step 1: Detect Crop Type
```bash
POST /api/v1/detect
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

**What happens:**
1. Fetches latest satellite imagery
2. AI analyzes spectral signatures
3. Classifies crop type (maize, wheat, etc.)
4. Stores result in database

**Response:**
```json
{
  "crop_type": "maize",
  "confidence": 0.87,
  "imagery_source": "sentinel2"
}
```

### Step 2: Assess Crop Health
```bash
POST /api/v1/health
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

**What happens:**
1. Calculates NDVI from satellite bands
2. Pixel-level analysis
3. Health classification
4. Weather data integration
5. Drought risk assessment

**Response:**
```json
{
  "health_status": "healthy",
  "healthy_percentage": 75.5,
  "stressed_percentage": 4.5,
  "ndvi_mean": 0.65,
  "soil_moisture": 0.72
}
```

### Step 3: View on Map
```bash
GET /api/v1/visualization/map-view
```

**What you see:**
- Interactive map
- All detected fields as markers
- Color-coded by health status
- Click markers for details

---

## Where Everything is Stored

### Database Tables:

1. **`crop_detections`**
   - Crop type, location, confidence
   - Imagery source, date
   - All predictions

2. **`crop_health`**
   - NDVI statistics
   - Health status
   - Soil moisture
   - Drought risk

3. **`crop_maps`**
   - Regional distributions
   - Crop counts by type
   - Aggregated statistics

4. **`fields`**
   - Field locations
   - Farmer information
   - Area data

---

## Access Points Summary

### API Endpoints:
- **`POST /api/v1/detect`** - Detect crop type
- **`POST /api/v1/health`** - Assess crop health
- **`POST /api/v1/map`** - Generate regional crop map
- **`GET /api/v1/visualization/map-view`** - Interactive map ⭐ NEW
- **`GET /api/v1/visualization/health-heatmap`** - Health heatmap ⭐ NEW
- **`GET /api/v1/alerts`** - System alerts

### Web Interface:
- **`http://localhost:8000/`** - Welcome page
- **`http://localhost:8000/docs`** - API documentation (test endpoints)
- **`http://localhost:8000/api/v1/visualization/map-view`** - Map view

---

## Understanding the Data

### Health Status Colors:
- 🟢 **Green** = Healthy (NDVI > 0.6)
  - Good vegetation
  - No stress indicators
  - Optimal growing conditions

- 🟡 **Yellow** = Moderate (NDVI 0.3-0.6)
  - Fair vegetation
  - Some stress possible
  - Monitor closely

- 🔴 **Red** = Stressed (NDVI < 0.3)
  - Poor vegetation
  - Possible drought/pest
  - Action needed

### Crop Type Identification:
- AI analyzes spectral "fingerprint"
- Each crop has unique signature
- Confidence scores show certainty
- Multiple crops possible

---

## Next Steps

1. **Run Detections** - Use `/detect` endpoint for fields
2. **Check Health** - Use `/health` endpoint
3. **View Map** - Go to `/visualization/map-view`
4. **Generate Reports** - Use `/map` for regional data
5. **Monitor Alerts** - Check `/alerts` for issues

The system is now ready to visualize all your crop data! 🌾

