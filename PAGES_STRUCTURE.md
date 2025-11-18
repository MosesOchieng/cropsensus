# 📄 CROPSENSUS Pages Structure

## Overview

CROPSENSUS now has organized pages for different user types and purposes:

---

## 🏠 Main Pages

### 1. Landing Page - `/`
**Purpose:** Main marketing/home page for all users

**Features:**
- Hero section with call-to-action
- Features overview
- Use cases for different user types (Farmers, Agribusinesses, Governments, Insurers)
- Statistics and benefits
- Navigation to other pages

**Access:** http://localhost:8000/

**For:** General visitors, farmers, agribusinesses, governments, insurers

---

### 2. For Farmers Page - `/for-farmers`
**Purpose:** Landing page specifically for farmers

**Features:**
- Step-by-step guide on how to register land
- What farmers need (title deed number)
- How it works (3 steps)
- Benefits for farmers
- Links to registration

**Access:** http://localhost:8000/for-farmers

**For:** Kenyan farmers

---

### 3. API Welcome Page - `/api`
**Purpose:** Technical API information for developers

**Features:**
- API status indicator
- Links to API documentation (Swagger UI)
- Links to ReDoc
- Links to API endpoints
- Health check

**Access:** http://localhost:8000/api

**For:** Developers, API users, technical users

---

## 🌾 Farmer Pages

### 4. Farmer Land Dashboard - `/api/v1/farmer/my-land/{title_deed_number}/view`
**Purpose:** Interactive dashboard for farmers to view their land

**Features:**
- Interactive map showing land location
- Current crop detected
- Health status with visual indicators
- Location information
- Land area
- Latest detection
- Health assessment
- Action buttons

**Example:** http://localhost:8000/api/v1/farmer/my-land/LR209/75/1234/view

**For:** Registered farmers

---

## 📚 Documentation Pages

### 5. API Documentation (Swagger UI) - `/docs`
**Purpose:** Interactive API documentation

**Features:**
- Test endpoints
- View request/response schemas
- Try out API calls
- View authentication requirements

**Access:** http://localhost:8000/docs

**For:** Developers

---

### 6. ReDoc - `/redoc`
**Purpose:** Alternative API documentation

**Features:**
- Clean, readable API docs
- Better for reading (not testing)

**Access:** http://localhost:8000/redoc

**For:** Developers

---

## 🔄 Page Flow

### For Farmers:
```
1. Landing Page (/)
   ↓
2. For Farmers Page (/for-farmers)
   ↓
3. Register Land (API endpoint or /docs)
   ↓
4. View Dashboard (/api/v1/farmer/my-land/{title_deed}/view)
```

### For Developers:
```
1. Landing Page (/)
   ↓
2. API Welcome Page (/api)
   ↓
3. API Documentation (/docs)
   ↓
4. Test Endpoints
```

### For Other Users:
```
1. Landing Page (/)
   ↓
2. Learn about use cases
   ↓
3. Access API via /docs or /api
```

---

## 📁 File Structure

```
src/
├── api/
│   ├── pages.py          # Main pages (/, /for-farmers, /api)
│   ├── farmer_routes.py  # Farmer API endpoints
│   ├── farmer_web.py     # Farmer web dashboard
│   └── routes.py         # Main API routes
└── main.py               # FastAPI app (includes routers)
```

---

## 🎨 Design Philosophy

### Landing Page (`/`)
- **Purpose:** Marketing and user acquisition
- **Design:** Modern, colorful, engaging
- **Content:** Features, benefits, use cases
- **Call-to-action:** "I'm a Farmer" or "View API"

### For Farmers Page (`/for-farmers`)
- **Purpose:** Guide farmers through registration
- **Design:** Clean, step-by-step, friendly
- **Content:** How to register, what they need
- **Call-to-action:** Register land

### API Welcome Page (`/api`)
- **Purpose:** Technical information
- **Design:** Clean, professional, functional
- **Content:** API status, documentation links
- **Call-to-action:** View documentation

### Farmer Dashboard (`/api/v1/farmer/my-land/{title_deed}/view`)
- **Purpose:** Show farmer their land information
- **Design:** Interactive, data-rich, user-friendly
- **Content:** Map, crop info, health status
- **Call-to-action:** Update information

---

## ✅ Benefits of This Structure

1. **Separation of Concerns**
   - Marketing pages separate from API pages
   - Farmer pages separate from developer pages
   - Clean organization

2. **User Experience**
   - Farmers have their own landing page
   - Developers have their own API page
   - General visitors see marketing page

3. **Maintainability**
   - Easy to update marketing content
   - Easy to update API documentation
   - Clear file structure

4. **Scalability**
   - Easy to add new pages
   - Easy to add new user types
   - Clear routing structure

---

## 🚀 Quick Access

- **Landing Page:** http://localhost:8000/
- **For Farmers:** http://localhost:8000/for-farmers
- **API Page:** http://localhost:8000/api
- **API Docs:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 📝 Notes

- All pages are responsive (mobile-friendly)
- Navigation links between pages
- Consistent branding across pages
- Fast loading times
- SEO-friendly structure

---

Your pages are now organized and ready to use! 🎉

