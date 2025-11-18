# 👨‍🌾 Farmer Quick Start: Using Title Deed Numbers

## 🌾 For Kenyan Farmers

Register your land using your Kenya title deed number and get automatic updates about your crops!

---

## 🚀 Quick Steps

### 1. Register Your Land

**Using API Docs:**
1. Go to: http://localhost:8000/docs
2. Find: `POST /api/v1/farmer/register-by-title-deed`
3. Click "Try it out"
4. Enter:
   ```json
   {
     "title_deed_number": "LR209/75/1234",
     "farmer_name": "John Kipchoge",
     "county": "Nairobi",
     "village": "Kibera",
     "area_hectares": 2.5
   }
   ```
5. Click "Execute"

**Using curl:**
```bash
curl -X POST "http://localhost:8000/api/v1/farmer/register-by-title-deed" \
  -H "Content-Type: application/json" \
  -d '{
    "title_deed_number": "LR209/75/1234",
    "farmer_name": "John Kipchoge",
    "county": "Nairobi"
  }'
```

### 2. View Your Land Dashboard

**Beautiful Web Page:**
```
http://localhost:8000/api/v1/farmer/my-land/LR209/75/1234/view
```

**What You See:**
- 🗺️ Interactive map of your land
- 📊 Current crop detected
- 🏥 Health status (green/yellow/red)
- 📍 Location information
- 📏 Land area

### 3. Get Detailed Information

**API Endpoint:**
```
GET /api/v1/farmer/my-land/LR209/75/1234
```

**Returns:**
- Satellite imagery of your land
- NDVI visualization (health map)
- Latest crop detection
- Health assessment
- Recent updates

### 4. Update Information

**Trigger Fresh Analysis:**
```
POST /api/v1/farmer/my-land/LR209/75/1234/update
```

This fetches latest satellite imagery and analyzes your land.

---

## 📋 Title Deed Format

Kenya title deeds follow this format:
- `LR209/75/1234` (Land Registration)
- `LR1234/567`
- `CR123/45` (County Registry)

**Rules:**
- Starts with `LR` or `CR`
- Followed by numbers separated by `/`
- Example: `LR209/75/1234`

---

## 🎯 Complete Example

### Step 1: Register
```json
POST /api/v1/farmer/register-by-title-deed
{
  "title_deed_number": "LR209/75/1234",
  "farmer_name": "John Kipchoge",
  "county": "Nairobi"
}
```

### Step 2: View Dashboard
```
http://localhost:8000/api/v1/farmer/my-land/LR209/75/1234/view
```

### Step 3: Get Updates
```
GET /api/v1/farmer/my-land/LR209/75/1234
```

### Step 4: Update
```
POST /api/v1/farmer/my-land/LR209/75/1234/update
```

---

## ✨ What Farmers Get

✅ **Land Location** - See your land on map using title deed  
✅ **Crop Detection** - Know what's growing automatically  
✅ **Health Monitoring** - Track crop health with visual indicators  
✅ **Satellite Images** - See actual images of your land  
✅ **NDVI Visualization** - Color-coded health map  
✅ **Automatic Updates** - Regular monitoring  
✅ **Alerts** - Get notified of issues  

---

## 🔄 Integration Options

### Current: Manual Registration
- Farmer provides title deed number
- System looks up GPS coordinates
- Registers field
- Provides updates

### Future: Kenya Land Registry Integration
- Integrate with e-Citizen API
- Integrate with Ardhisasa System
- Automatic title deed lookup
- County registry integration

---

## 📱 Mobile App (Future)

- Scan title deed QR code
- Automatic registration
- Push notifications
- Offline mode

---

## 🎉 Ready to Use!

1. ✅ Register your title deed
2. ✅ View your dashboard
3. ✅ Get automatic updates
4. ✅ Monitor your crops

Your land, now visible from space! 🛰️🌾

