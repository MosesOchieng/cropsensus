# How CROPSENSUS Works: Mapping, AI, and Crop Health

## 🛰️ Complete Workflow: From Satellite to Crop Health

### Step-by-Step Process:

```
1. SATELLITE IMAGERY
   ↓
2. SPECTRAL ANALYSIS (Computer Vision)
   ↓
3. AI CROP CLASSIFICATION
   ↓
4. VEGETATION INDICES (NDVI, EVI)
   ↓
5. HEALTH ASSESSMENT
   ↓
6. MAPPING & VISUALIZATION
```

---

## 1. 📡 Satellite Imagery Collection

**What happens:**
- Satellites (Sentinel-2, Landsat, Planet) capture multispectral images
- Images contain multiple bands: Red, Green, Blue, NIR (Near-Infrared), SWIR (Shortwave Infrared)

**How it's processed:**
```python
# In satellite_processor.py
- Fetches latest imagery for GPS coordinates
- Extracts spectral bands (Red, Green, Blue, NIR, SWIR)
- Filters by cloud coverage
- Returns processed imagery data
```

**API Endpoint:** `POST /api/v1/detect`
- Input: GPS coordinates (latitude, longitude)
- Output: Satellite imagery bands ready for analysis

---

## 2. 🤖 AI/ML Crop Classification

**How AI recognizes crops:**

### Spectral Signatures:
Every crop has a unique "fingerprint" - how it reflects light:
- **Maize**: Reflects more NIR, less Red
- **Tea**: Different spectral pattern
- **Wheat**: Distinct signature
- **Sugarcane**: Unique pattern

### Machine Learning Process:

1. **Feature Extraction:**
   ```python
   # Extracts spectral features
   - Raw band values (Red, Green, Blue, NIR, SWIR)
   - Vegetation indices (NDVI, EVI)
   - Calculated statistics
   ```

2. **AI Model Prediction:**
   ```python
   # Uses deep learning model (TensorFlow) or RandomForest
   - Input: Spectral features
   - Output: Crop type probabilities
   - Example: 87% maize, 8% wheat, 5% beans
   ```

3. **Confidence Scoring:**
   - High confidence (>70%): Strong crop identification
   - Medium (50-70%): Likely crop type
   - Low (<50%): Needs verification

**API Endpoint:** `POST /api/v1/detect`
```json
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

Returns:
```json
{
  "crop_type": "maize",
  "confidence": 0.87,
  "all_predictions": {
    "maize": 0.87,
    "wheat": 0.08,
    "beans": 0.05
  }
}
```

---

## 3. 🌿 Computer Vision for Crop Health

### Vegetation Indices (Computer Vision Analysis):

**NDVI (Normalized Difference Vegetation Index):**
```
NDVI = (NIR - Red) / (NIR + Red)
```
- **Values:**
  - -1.0 to 0.0 = No vegetation (water, soil)
  - 0.0 to 0.3 = Stressed/Low vegetation
  - 0.3 to 0.6 = Moderate vegetation
  - 0.6 to 1.0 = Healthy vegetation

**EVI (Enhanced Vegetation Index):**
- More sensitive in high biomass areas
- Better for dense crops

**Health Classification:**
```python
# In vegetation_indices.py
- Calculates NDVI for every pixel
- Creates health map:
  - Green pixels (NDVI > 0.6) = Healthy
  - Yellow pixels (0.3-0.6) = Moderate
  - Red pixels (< 0.3) = Stressed
```

**API Endpoint:** `POST /api/v1/health`
```json
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

Returns:
```json
{
  "health_status": "healthy",
  "ndvi_statistics": {
    "mean_ndvi": 0.65,
    "healthy_percentage": 75.5,
    "moderate_percentage": 20.0,
    "stressed_percentage": 4.5
  },
  "soil_moisture": 0.72,
  "drought_risk": {
    "risk_level": "low",
    "score": 0.15
  }
}
```

---

## 4. 🗺️ Mapping and Visualization

### How Mapping Works:

1. **Field Detection:**
   - Multiple fields analyzed across a region
   - Each field has GPS coordinates + crop type + health status

2. **Regional Mapping:**
   - Define bounding box (min/max lat/lon)
   - Query all detections in that area
   - Aggregate by crop type
   - Generate distribution map

**API Endpoint:** `POST /api/v1/map`
```json
{
  "min_latitude": -1.5,
  "max_latitude": -1.0,
  "min_longitude": 36.5,
  "max_longitude": 37.0,
  "region_name": "Nairobi County"
}
```

Returns crop distribution:
```json
{
  "region_name": "Nairobi County",
  "total_fields": 150,
  "crop_distribution": {
    "maize": {"count": 80},
    "wheat": {"count": 40},
    "tea": {"count": 30}
  }
}
```

---

## 5. 📊 Where Visualization Happens

### Current Implementation:
- **Data Storage**: All detections stored in database
- **API Endpoints**: Return JSON data
- **Visualization**: Can be done via:
  1. API documentation (`/docs`) - Test endpoints interactively
  2. Custom frontend (to be built)
  3. Map visualization endpoints (see below)

### What's Needed for Full Visualization:
1. **Interactive Map** - Show fields on map with colors by crop/health
2. **Dashboard** - Charts, statistics, trends
3. **Heatmaps** - Visual health status overlay
4. **Time Series** - Track health over time

---

## 🔬 Technical Details

### Spectral Analysis Process:

1. **Image Preprocessing:**
   - Cloud masking
   - Atmospheric correction
   - Band alignment

2. **Feature Extraction:**
   ```python
   # Extract from imagery bands
   features = [
       blue_band, green_band, red_band,
       nir_band, swir1_band, swir2_band,
       ndvi, evi, ndwi  # Vegetation indices
   ]
   ```

3. **AI Classification:**
   - Deep learning model (TensorFlow) OR
   - Random Forest (scikit-learn) fallback
   - Trained on labeled field data
   - Outputs probabilities for each crop type

4. **Health Assessment:**
   - Pixel-level NDVI calculation
   - Statistics aggregation
   - Classification: Healthy/Moderate/Stressed
   - Drought risk from weather data

---

## 📍 Where Data is Stored

All analyzed data is stored in the database:

- **`crop_detections`** - Crop type, location, confidence
- **`crop_health`** - NDVI, health status, soil moisture
- **`crop_maps`** - Regional distributions
- **`fields`** - Field locations and metadata
- **`alerts`** - Health alerts and notifications

---

## 🎯 How to Use It

### 1. Detect Crop Type:
```bash
POST /api/v1/detect
Body: {"latitude": -1.286, "longitude": 36.817}
→ Returns: crop_type, confidence
```

### 2. Assess Health:
```bash
POST /api/v1/health
Body: {"latitude": -1.286, "longitude": 36.817}
→ Returns: health_status, NDVI stats, drought risk
```

### 3. Generate Map:
```bash
POST /api/v1/map
Body: {bounding box coordinates}
→ Returns: crop distribution for region
```

### 4. View All Data:
- Access `/docs` for interactive testing
- Query database for historical data
- Build custom visualization frontend

---

## 🚀 Next Steps for Full Visualization

1. **Add Map Endpoint** - Interactive map with markers
2. **Dashboard** - Visual charts and statistics
3. **Real-time Updates** - Live health monitoring
4. **Mobile App** - For field scouts

The foundation is ready - now you can build visualizations on top!

