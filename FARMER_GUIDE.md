# 👨‍🌾 Farmer Guide: Using CROPSENSUS with Title Deed Numbers

## For Kenyan Farmers

CROPSENSUS now supports **Kenya title deed numbers**! Farmers can register their land using their title deed and get automatic updates about their crops.

---

## 🌾 How It Works

### Step 1: Register Your Land by Title Deed

**Endpoint:** `POST /api/v1/farmer/register-by-title-deed`

**Example Request:**
```json
{
  "title_deed_number": "LR209/75/1234",
  "farmer_name": "John Kipchoge",
  "county": "Nairobi",
  "village": "Kibera",
  "area_hectares": 2.5
}
```

**What Happens:**
1. System looks up title deed number
2. Gets GPS coordinates for your land
3. Registers your field
4. Ready for monitoring!

**Response:**
```json
{
  "message": "Land registered successfully! Title Deed: LR209/75/1234",
  "status": "success",
  "field_id": "field_LR209_75_1234_..."
}
```

---

### Step 2: View Your Land Dashboard

**Web Page:** `GET /api/v1/farmer/my-land/{title_deed_number}/view`

**Example:**
```
http://localhost:8000/api/v1/farmer/my-land/LR209/75/1234/view
```

**What You See:**
- 🗺️ Interactive map showing your land location
- 📊 Current crop type detected
- 🏥 Health status with visual indicator
- 📍 Location information
- 📏 Land area
- 🔄 Update buttons

**Visual Features:**
- Green indicator = Healthy crops
- Yellow indicator = Moderate health
- Red indicator = Stressed crops
- Map with your field marked

---

### Step 3: Get Detailed Land Information

**API Endpoint:** `GET /api/v1/farmer/my-land/{title_deed_number}`

**Returns:**
```json
{
  "title_deed_number": "LR209/75/1234",
  "location": {
    "latitude": -1.286389,
    "longitude": 36.817223
  },
  "farmer_name": "John Kipchoge",
  "county": "Nairobi",
  "area_hectares": 2.5,
  "latest_detection": {
    "crop_type": "maize",
    "confidence": 0.87,
    "detection_date": "2024-01-15T10:30:00"
  },
  "latest_health": {
    "health_status": "healthy",
    "ndvi_mean": 0.65,
    "healthy_percentage": 75.5,
    "soil_moisture": 0.72
  },
  "satellite_image_url": "data:image/png;base64,...",
  "ndvi_image_url": "data:image/png;base64,...",
  "updates": [
    {
      "type": "detection",
      "crop_type": "maize",
      "date": "2024-01-15T10:30:00"
    }
  ]
}
```

---

### Step 4: Update Land Information

**Endpoint:** `POST /api/v1/farmer/my-land/{title_deed_number}/update`

This triggers:
- 📡 Latest satellite imagery fetch
- 🤖 Crop detection
- 🏥 Health assessment
- 📊 NDVI calculation

---

## 📱 For Farmers: Simple Steps

### Option 1: Using the Web Interface

1. **Register your land:**
   - Go to API docs: http://localhost:8000/docs
   - Find: `POST /api/v1/farmer/register-by-title-deed`
   - Enter your title deed number
   - Click "Execute"

2. **View your land:**
   - Go to: `http://localhost:8000/api/v1/farmer/my-land/YOUR_TITLE_DEED/view`
   - See beautiful dashboard with:
     - Map of your land
     - Current crops
     - Health status
     - Updates

### Option 2: Using SMS/USSD (Future)

This would require integration with:
- Mobile network operators
- SMS gateway
- USSD platform

**Example Flow:**
```
Farmer: *123*TITLE*LR209/75/1234#
System: Land registered! Check updates at cropsensus.com/my-land/LR209/75/1234
```

---

## 🗺️ What Farmers See

### Land Dashboard Shows:

1. **Field Location Map**
   - Interactive map
   - Your field marked with GPS coordinates
   - Zoom in/out to see surroundings

2. **Current Crop Detection**
   - What crop is growing (maize, wheat, tea, etc.)
   - Confidence level (how certain)
   - Last detection date

3. **Health Status**
   - Overall health (Healthy/Moderate/Stressed)
   - Visual color indicator
   - Percentage of healthy area

4. **Satellite Imagery**
   - Actual satellite image of your land
   - NDVI visualization showing health zones
   - Green = healthy, Yellow = moderate, Red = stressed

5. **Recent Updates**
   - Latest detections
   - Health assessments
   - Alerts (drought, pests, etc.)

---

## 🔄 Automatic Updates

Once registered, the system can:
- ✅ Monitor your land automatically
- ✅ Send alerts for issues
- ✅ Track crop growth over time
- ✅ Provide harvest predictions

---

## 📋 Title Deed Format

### Kenya Title Deed Numbers:

**Format Examples:**
- `LR209/75/1234` - Land Registration
- `LR1234/567` - Land Registration
- `CR123/45` - County Registry

**Format Rules:**
- Starts with `LR` or `CR`
- Followed by numbers separated by `/`
- Example: `LR209/75/1234`

---

## 🎯 Complete Example

### 1. Register Land:
```bash
POST /api/v1/farmer/register-by-title-deed
{
  "title_deed_number": "LR209/75/1234",
  "farmer_name": "John Kipchoge",
  "county": "Nairobi"
}
```

### 2. View Dashboard:
```
GET /api/v1/farmer/my-land/LR209/75/1234/view
```
Beautiful web page with all information!

### 3. Get Detailed Data:
```
GET /api/v1/farmer/my-land/LR209/75/1234
```
JSON with all details including satellite images

### 4. Update Information:
```
POST /api/v1/farmer/my-land/LR209/75/1234/update
```
Triggers fresh satellite analysis

---

## 🌍 Integration with Kenya Land Registry

### Current Implementation:
- Sample database for demonstration
- Title deed lookup functionality
- Registration support

### For Production:
Integrate with:
1. **e-Citizen API** (https://www.ecitizen.go.ke/)
   - Official Kenya government platform
   - Title deed verification

2. **Ardhisasa System** (https://ardhisasa.lands.go.ke/)
   - Land registration system
   - GPS coordinate lookup

3. **County Land Registries**
   - County-specific APIs
   - Title deed to GPS mapping

---

## 📱 Mobile App Integration (Future)

### Features:
- Farmers scan title deed QR code
- Automatic registration
- Push notifications for updates
- Offline mode for field visits

---

## ✅ Quick Start for Farmers

1. **Get your title deed number**
   - Format: `LR209/75/1234` or `CR123/45`

2. **Register:**
   - Visit: http://localhost:8000/docs
   - Use: `POST /api/v1/farmer/register-by-title-deed`
   - Enter your title deed number

3. **View your land:**
   - Visit: `http://localhost:8000/api/v1/farmer/my-land/YOUR_TITLE_DEED/view`
   - See your dashboard!

4. **Get updates:**
   - System automatically monitors your land
   - View updates on your dashboard
   - Get alerts for issues

---

## 🎉 Benefits for Farmers

✅ **Easy Registration** - Just provide title deed number  
✅ **Visual Dashboard** - See your land on map  
✅ **Crop Detection** - Know what's growing  
✅ **Health Monitoring** - Track crop health  
✅ **Satellite Imagery** - See actual images of your land  
✅ **Automatic Updates** - Regular monitoring  
✅ **Alerts** - Get notified of issues  

Your land, now visible from space! 🛰️🌾

