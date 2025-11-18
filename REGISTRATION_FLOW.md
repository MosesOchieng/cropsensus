# 📋 Complete Registration Flow for Farmers

## 🌾 Step-by-Step Process

### Step 1: Introduction to CROPSENSUS Bot

**Farmer sends:** `*start`

**Bot responds:**
```
🌾 Welcome to CROPSENSUS!
The Intelligent Crop Awareness System for Africa

👋 Hello! I'm Cropsensus, your AI-powered crop monitoring assistant.

What I Can Do:
🌾 Detect what crops are growing in your fields
🏥 Monitor crop health in real-time
🛰️ Use satellite imagery to analyze your farm
📍 Show you maps of your land with crop zones
💧 Track soil moisture and drought risk
⚡ Send alerts when crops need attention
📊 Provide detailed farm zone information
```

---

### Step 2: Register Land

**Farmer sends:** `*register LR209/75/1234 John Kipchoge john@email.com`

**What Happens:**
1. ✅ System validates title deed format
2. ✅ Looks up GPS coordinates from title deed
3. ✅ Creates field record in database
4. ✅ Generates 6-digit verification code
5. ✅ Stores farmer details (name, email, phone)
6. ✅ Sends verification email

**Bot responds:**
```
✅ Registration Started!

Title Deed: LR209/75/1234
County: Nairobi
Location: -1.286389, 36.817223

📧 Verification Email Sent!

A verification code has been sent to:
*john@email.com

Please check your email and verify:
*verify [CODE]

Example:
*verify 123456
```

---

### Step 3: Email Verification

**Farmer receives email:**
```
🌾 Welcome to CROPSENSUS!

Dear John Kipchoge,

Thank you for registering your land with CROPSENSUS.

Your verification code is: 123456

Title Deed: LR209/75/1234

This code will expire in 5 minutes.
```

**Farmer sends:** `*verify 123456`

**What Happens:**
1. ✅ System verifies code
2. ✅ Marks email as verified
3. ✅ Sends welcome email with map link
4. ✅ Grants access to full features

**Bot responds:**
```
✅ Email Verified Successfully!

Title Deed: LR209/75/1234
County: Nairobi

🎉 Congratulations! Your registration is complete.

Now You Can:
🗺️ View your land map: *map LR209/75/1234
📊 Check crop status: *status LR209/75/1234
🔄 Get latest update: *update LR209/75/1234
📍 See farm zones and areas: *map LR209/75/1234

Web Dashboard:
Visit: https://cropsensus.com/api/v1/farmer/my-land/LR209/75/1234/view
```

---

### Step 4: View Land Map

**Farmer sends:** `*map LR209/75/1234`

**Bot responds:**
```
🗺️ Your Land Map

Title Deed: LR209/75/1234
Location: -1.286389, 36.817223
County: Nairobi
Area: 2.5 hectares

🛰️ Satellite Imagery:
Sentinel-2 satellite imagery is available for your land.

View Interactive Map:
https://cropsensus.com/api/v1/farmer/my-land/LR209/75/1234/view

Farm Zones & Areas:

🟢 Healthy Zone: 75.5%
   - Optimal crop growth
   - Good vegetation coverage
   - NDVI: > 0.6

🟡 Moderate Zone: 20.3%
   - Adequate growth
   - May need attention
   - NDVI: 0.3-0.6

🔴 Stressed Zone: 4.2%
   - Needs immediate attention
   - Possible drought or disease
   - NDVI: < 0.3

🌾 Crop Detected:
Type: Maize
Confidence: 87%
```

---

### Step 5: Get Latest Update

**Farmer sends:** `*update LR209/75/1234`

**What Happens:**
1. ✅ Fetches latest Sentinel-2 satellite imagery
2. ✅ Runs AI crop detection
3. ✅ Calculates NDVI/EVI
4. ✅ Assesses crop health zones
5. ✅ Gets weather data
6. ✅ Estimates soil moisture
7. ✅ Assesses drought risk
8. ✅ Stores all results in database

**Bot responds:**
```
✅ Update Complete!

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

Check full details:
*status LR209/75/1234
```

---

### Step 6: View Web Dashboard

**Farmer visits:** https://cropsensus.com/api/v1/farmer/my-land/LR209/75/1234/view

**What They See:**
- 🗺️ Interactive map with Sentinel-2 imagery overlay
- 📍 Field location marker
- 🟢 Healthy zones (green circles)
- 🟡 Moderate zones (yellow circles)
- 🔴 Stressed zones (red circles)
- 📊 Crop detection results
- 🏥 Health assessment
- 📏 Area measurements
- 🌾 Crop type information

---

## 🗺️ Map Features

### Interactive Map Shows:

1. **Satellite Imagery Overlay**
   - Switch between OpenStreetMap and Sentinel-2 views
   - Real satellite imagery of the farm
   - High-resolution crop visualization

2. **Field Boundary**
   - Blue circle showing registered land area
   - Calculated from title deed area

3. **Health Zones**
   - **Green zone** = Healthy (NDVI > 0.6)
   - **Yellow zone** = Moderate (NDVI 0.3-0.6)
   - **Red zone** = Stressed (NDVI < 0.3)

4. **Crop Information**
   - Crop type detected
   - Confidence level
   - Detection date

---

## 📧 Email Flow

### Verification Email:
```
Subject: CROPSENSUS - Verify Your Registration

🌾 Welcome to CROPSENSUS!

Dear [Farmer Name],

Your verification code is: [CODE]

Title Deed: [TITLE_DEED]

This code will expire in 5 minutes.

Once verified, you will be able to:
✅ View satellite imagery of your land
✅ Get crop detection and health status
✅ Receive automatic updates via WhatsApp
✅ Access detailed farm zone information
```

### Welcome Email:
```
Subject: CROPSENSUS - Registration Complete!

🌾 Welcome to CROPSENSUS!

Dear [Farmer Name],

Your land has been successfully registered and verified!

Title Deed: [TITLE_DEED]

🎉 What's Next?

1. View Your Land Map: [MAP_URL]
   - See satellite imagery of your field
   - View crop zones and health areas
   - Explore different farm zones

2. Use WhatsApp Bot:
   - Send *start to get started
   - Send *status [TITLE_DEED] to check your crops
   - Send *update [TITLE_DEED] to get latest analysis

3. Access Your Dashboard:
   - Visit: [DASHBOARD_URL]
   - View interactive maps
   - See crop detection results
   - Monitor health status
```

---

## ✅ Complete Feature List

### Registration:
- ✅ Title deed validation
- ✅ GPS coordinate lookup
- ✅ Farmer details collection (name, email, phone)
- ✅ Email verification with code
- ✅ Automatic email sending

### Map & Visualization:
- ✅ Interactive map with Leaflet
- ✅ Sentinel-2 satellite imagery overlay
- ✅ Field boundary visualization
- ✅ Health zone overlays (green/yellow/red)
- ✅ Crop type markers
- ✅ Area measurements
- ✅ Zone information (healthy/moderate/stressed percentages)

### Data & Analysis:
- ✅ Real-time satellite imagery fetching
- ✅ AI crop detection
- ✅ NDVI/EVI calculation
- ✅ Health zone analysis
- ✅ Weather data integration
- ✅ Soil moisture estimation
- ✅ Drought risk assessment

---

## 🎯 What Farmers Get

### After Registration:
- ✅ Email verification code
- ✅ Welcome email with links
- ✅ Access to WhatsApp bot
- ✅ Access to web dashboard

### After Verification:
- ✅ Full access to all features
- ✅ Interactive map with Sentinel imagery
- ✅ Zone information (healthy/moderate/stressed)
- ✅ Crop detection results
- ✅ Health assessments
- ✅ Automatic alerts

### On Web Dashboard:
- ✅ Beautiful interactive map
- ✅ Sentinel-2 imagery overlay
- ✅ Health zones visualization
- ✅ Crop information
- ✅ Latest detection results
- ✅ Health assessment details

---

## 🚀 Quick Commands Summary

```
*start           - Introduction to Cropsensus bot
*register [TD] [NAME] [EMAIL]  - Register land
*verify [CODE]   - Verify email
*map [TD]        - View map with Sentinel imagery & zones
*status [TD]     - Check crop status
*update [TD]     - Get latest analysis
*help            - Show help
*menu            - Show menu
```

---

**Your complete registration and mapping system is ready!** 🗺️🌾

