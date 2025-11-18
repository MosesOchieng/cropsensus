# 📱 WhatsApp Bot - What It Can Do

## ✅ Fully Connected to CROPSENSUS APIs!

The WhatsApp bot is **fully integrated** with all CROPSENSUS APIs and can do everything!

---

## 🔗 What's Connected

### 1. **Database Integration** ✅
- ✅ Reads from `Field` table
- ✅ Stores to `CropDetection` table  
- ✅ Stores to `CropHealth` table
- ✅ Creates `Alert` records

### 2. **Satellite Imagery API** ✅
- ✅ Calls `SatelliteProcessor.process_field()`
- ✅ Fetches Sentinel-2 satellite imagery
- ✅ Extracts spectral bands (Red, Green, Blue, NIR, SWIR)

### 3. **Crop Detection API** ✅
- ✅ Calls `CropClassifier.predict()`
- ✅ Uses AI/ML models to identify crops
- ✅ Returns crop type and confidence
- ✅ Stores results in database

### 4. **Health Assessment API** ✅
- ✅ Calls `VegetationIndices.calculate_ndvi()`
- ✅ Calculates NDVI, EVI from satellite data
- ✅ Assesses crop health (healthy/moderate/stressed)
- ✅ Stores health statistics

### 5. **Weather API** ✅
- ✅ Calls `WeatherProcessor.get_weather_data()`
- ✅ Estimates soil moisture
- ✅ Assesses drought risk
- ✅ Combines with satellite data

### 6. **Alert System** ✅
- ✅ Automatically generates alerts
- ✅ Detects crop stress
- ✅ Warns about drought risk
- ✅ Stores alerts in database

---

## 💬 What Farmers Can Do

### `*start`
**Welcome message and instructions**

### `*register [TITLE_DEED]`
**Register land by title deed number**
- ✅ Looks up GPS coordinates from title deed
- ✅ Creates field record in database
- ✅ Links to farmer's phone number
- ✅ Returns confirmation

**Example:**
```
You: *register LR209/75/1234
Bot: ✅ Land Registered Successfully!
     Title Deed: LR209/75/1234
     County: Nairobi
     Location: -1.286389, 36.817223
```

---

### `*status [TITLE_DEED]`
**Check current crop status**
- ✅ Reads from database
- ✅ Shows latest crop detection
- ✅ Shows health assessment
- ✅ Displays NDVI values
- ✅ Shows healthy/stressed percentages

**Example:**
```
You: *status LR209/75/1234
Bot: 📊 Your Land Status
     Crop: Maize
     Health: Healthy 🟢
     Healthy Area: 75.5%
     NDVI: 0.65
```

---

### `*update [TITLE_DEED]` ⚡ **FULLY CONNECTED!**
**Get latest update - Actually processes everything!**

This command:
1. ✅ **Fetches satellite imagery** using `SatelliteProcessor`
2. ✅ **Detects crops** using AI model (`CropClassifier`)
3. ✅ **Calculates NDVI/EVI** using `VegetationIndices`
4. ✅ **Assesses health** (healthy/moderate/stressed)
5. ✅ **Gets weather data** using `WeatherProcessor`
6. ✅ **Estimates soil moisture**
7. ✅ **Assesses drought risk**
8. ✅ **Generates alerts** if needed
9. ✅ **Stores everything** in database
10. ✅ **Returns detailed results** to farmer

**Example:**
```
You: *update LR209/75/1234
Bot: ✅ Update Complete!
     Title Deed: LR209/75/1234
     
     🌾 Crop Detected:
     Type: Maize
     Confidence: 87%
     
     🏥 Health Status:
     🟢 Status: Healthy
     Healthy Area: 75.5%
     NDVI: 0.65
     
     💧 Soil Moisture: 72%
     ⚠️ Drought Risk: Low
```

---

### `*help` and `*menu`
**Get help and see menu**

---

## 🔄 Complete Workflow

### When Farmer Types `*update LR209/75/1234`:

```
1. WhatsApp → Bot receives message
   ↓
2. Bot finds field by title deed
   ↓
3. Calls SatelliteProcessor.process_field()
   → Fetches Sentinel-2 imagery
   ↓
4. Calls CropClassifier.predict()
   → AI identifies crop (e.g., Maize, 87% confidence)
   ↓
5. Calls VegetationIndices.calculate_ndvi()
   → Calculates NDVI from Red and NIR bands
   ↓
6. Calls VegetationIndices.assess_health()
   → Determines healthy/stressed areas
   ↓
7. Calls WeatherProcessor.get_weather_data()
   → Gets current weather conditions
   ↓
8. Calls WeatherProcessor.estimate_soil_moisture()
   → Estimates soil moisture from NDVI + weather
   ↓
9. Calls WeatherProcessor.assess_drought_risk()
   → Assesses drought risk level
   ↓
10. Stores everything in database:
    - CropDetection record
    - CropHealth record
    - Alert record (if needed)
    ↓
11. Bot sends WhatsApp message with results!
```

---

## 📊 Data Flow

```
WhatsApp Message
    ↓
WhatsApp Bot Handler
    ↓
┌─────────────────────────────────────┐
│  CROPSENSUS Core APIs              │
├─────────────────────────────────────┤
│  • SatelliteProcessor              │
│  • CropClassifier                  │
│  • VegetationIndices               │
│  • WeatherProcessor                │
└─────────────────────────────────────┘
    ↓
Database (SQLite/PostgreSQL)
    ↓
Response to Farmer via WhatsApp
```

---

## 🎯 What Each Component Does

### SatelliteProcessor
- Fetches Sentinel-2 satellite imagery
- Extracts spectral bands (Red, Green, Blue, NIR, SWIR)
- Used by WhatsApp bot when farmer requests update

### CropClassifier
- AI/ML model for crop identification
- Analyzes spectral signatures
- Returns crop type + confidence
- Called automatically during update

### VegetationIndices
- Calculates NDVI (Normalized Difference Vegetation Index)
- Calculates EVI (Enhanced Vegetation Index)
- Assesses crop health zones
- Used for health assessment

### WeatherProcessor
- Gets weather data from OpenWeather API
- Estimates soil moisture
- Assesses drought risk
- Combined with satellite data

---

## ✅ Summary

**The WhatsApp bot is FULLY CONNECTED to all CROPSENSUS APIs!**

It can:
- ✅ Register land
- ✅ Read status from database
- ✅ **Actually process updates** (not just placeholders!)
- ✅ Detect crops using AI
- ✅ Assess health using NDVI
- ✅ Get weather data
- ✅ Estimate soil moisture
- ✅ Assess drought risk
- ✅ Generate alerts
- ✅ Store everything in database

**When a farmer types `*update`, the bot:**
1. Fetches real satellite imagery
2. Runs AI crop detection
3. Calculates health metrics
4. Gets weather data
5. Stores results
6. Sends detailed response

**Everything is connected and working!** 🚀

