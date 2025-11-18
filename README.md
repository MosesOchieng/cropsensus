# 🌾 CROPSENSUS — The Intelligent Crop Awareness System for Africa

CROPSENSUS is a next-generation satellite-powered, GPS-linked, AI crop sensing platform that can automatically identify what crops are growing in a field — whether tea, wheat, maize, sugarcane, potatoes, or vegetables — and then give actionable insights to farmers, agribusinesses, governments, and insurers.

It becomes the **"eyes of the land"**, giving real-time visibility of agriculture at the plot, county, and national level.

## ⭐ What CROPSENSUS Actually Does

CROPSENSUS uses:
- 🌐 **Satellite imagery** (Sentinel, Landsat, Planet)
- 🛰️ **Spectral signatures** of different crops
- 📍 **GPS-based ground truth data** from field scouts
- 🤖 **AI/ML classification models**
- 🌦️ **Weather + soil moisture data**
- 🚜 **Farm activity logs / IoT sensors** (optional)

...to build accurate, continuously updated crop maps.

### CROPSENSUS can tell:
- "This is wheat."
- "This is tea plantation."
- "This is sugarcane."
- "This field is maize mixed with beans."
- "This area was recently harvested."
- "This zone is under stress (drought/pest)."

It does this **without physically being on every farm**.

## 🧠 How CROPSENSUS Recognizes Crops

Every crop reflects sunlight differently. Tea has its own spectral pattern. Wheat has another. Sugarcane is different.

Satellites capture these spectral signatures. CROPSENSUS uses ML models trained on thousands of known sample fields to categorize fields by crop. GPS-labeled field data from scouts or farmers improves accuracy and constantly retrains the system.

The system then overlays:
- **NDVI** (Normalized Difference Vegetation Index)
- **EVI** (Enhanced Vegetation Index)
- **Moisture data**
- **Growth curves**
- **Vegetation indices**

to track crop health in real time.

**Result:** A fully automated crop-detection and monitoring system for entire regions.

## 🌱 What Makes CROPSENSUS Genius

### ✔ Automated National Crop Mapping
Governments no longer need manual surveys. CROPSENSUS produces up-to-date crop maps weekly.

### ✔ Detects Food Shortages Early
If maize isn't growing well, the system flags it long before harvest.

### ✔ Supports Climate and Drought Early Warning Systems
Satellite + soil moisture + weather data predict stress zones early.

### ✔ Helps Farmers with Targeted Advisory
It generates:
- Fertilizer advice based on crop type
- Pest alerts relevant to that particular crop
- Irrigation scheduling
- Yield forecasting

### ✔ Reduces Fraud in Subsidy Programs
You can digitally confirm:
- Who grows what
- Where they grow it
- How much land they have
- If inputs were used correctly

### ✔ Enables Better Supply Chain Planning for Agribusiness
Millers, tea factories, sugar companies, food processors get:
- Expected harvest volumes
- Field maturity tracking
- Transport planning routes
- Contract farming verification

### ✔ Perfect for Climate Finance and Carbon Projects
You can quantify:
- Land under regenerative farming
- Tree cover
- Intercropping
- Soil carbon performance

using satellite evidence.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- PostgreSQL (or SQLite for development)
- API keys for:
  - Sentinel Hub (optional, for Sentinel-2 imagery)
  - Planet API (optional, for Planet imagery)
  - NASA Earthdata (optional, for Landsat imagery)
  - OpenWeather API (optional, for weather data)

### Installation

1. **Clone the repository:**
```bash
cd "/home/kali/Crop Sensus"
```

2. **Create a virtual environment:**
```bash
# On Linux/Mac (required for Kali Linux):
python3 -m venv venv
source venv/bin/activate

# On Windows:
python -m venv venv
venv\Scripts\activate

# Or use the setup script (Linux/Mac):
./setup_env.sh
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

**Note for Kali Linux users:** You may need to install GDAL system dependencies first. See `KALI_SETUP.md` for detailed instructions.

If you encounter issues with geospatial packages (`rasterio`, `geopandas`), you can:
- Install system dependencies (see `KALI_SETUP.md`)
- Or use `requirements-minimal.txt` for basic functionality without satellite imagery processing

4. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your API keys and configuration
```

5. **Initialize the database:**
```bash
# For PostgreSQL, create the database first:
# createdb cropsensus

# The database tables will be created automatically on first run
```

6. **Run the application:**
```bash
# Development mode
python -m src.main

# Or using uvicorn directly
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

7. **Access the API:**
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 📚 API Endpoints

### Core Endpoints

#### `POST /api/v1/detect`
Detect crop type in a field using satellite imagery and ML.

**Request:**
```json
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

**Response:**
```json
{
  "field_id": "field_-1.286_36.817",
  "location": {
    "latitude": -1.286389,
    "longitude": 36.817223
  },
  "crop_type": "maize",
  "confidence": 0.87,
  "all_predictions": {
    "maize": 0.87,
    "wheat": 0.08,
    "beans": 0.05
  },
  "imagery_source": "sentinel2",
  "imagery_date": "2024-01-15T10:30:00",
  "processed_at": "2024-01-15T11:00:00"
}
```

#### `POST /api/v1/health`
Assess crop health using NDVI, EVI, and weather data.

**Request:**
```json
{
  "latitude": -1.286389,
  "longitude": 36.817223,
  "field_size_meters": 1000
}
```

**Response:**
```json
{
  "location": {
    "latitude": -1.286389,
    "longitude": 36.817223
  },
  "ndvi_statistics": {
    "mean_ndvi": 0.65,
    "median_ndvi": 0.67,
    "healthy_percentage": 75.5,
    "moderate_percentage": 20.0,
    "stressed_percentage": 4.5
  },
  "health_status": "healthy",
  "soil_moisture": 0.72,
  "drought_risk": {
    "risk_level": "low",
    "score": 0.15,
    "factors": []
  },
  "processed_at": "2024-01-15T11:00:00"
}
```

#### `POST /api/v1/map`
Generate crop map for a region.

**Request:**
```json
{
  "min_latitude": -1.5,
  "max_latitude": -1.0,
  "min_longitude": 36.5,
  "max_longitude": 37.0,
  "region_name": "Nairobi County",
  "region_type": "county"
}
```

#### `POST /api/v1/ground-truth`
Submit ground truth data from field scouts.

#### `POST /api/v1/fields`
Register a new field location.

#### `GET /api/v1/alerts`
Get system alerts (drought, stress, harvest time, etc.).

## 🏗️ Project Structure

```
Crop Sensus/
├── src/
│   ├── api/              # FastAPI routes and schemas
│   ├── models/           # ML models and database models
│   ├── processing/       # Satellite and weather processing
│   ├── utils/            # Utilities (GPS, vegetation indices)
│   └── main.py           # FastAPI application entry point
├── config/               # Configuration files
├── data/                 # Data directories (raw, processed, models)
├── tests/                # Unit tests
├── logs/                 # Application logs
├── requirements.txt      # Python dependencies
├── .env.example          # Example environment variables
└── README.md             # This file
```

## 🔧 Configuration

Configuration is managed through environment variables (see `.env.example`) and the `config/settings.py` file.

Key settings:
- `DATABASE_URL`: PostgreSQL connection string
- `SENTINELHUB_CLIENT_ID` / `SENTINELHUB_CLIENT_SECRET`: Sentinel Hub credentials
- `PLANET_API_KEY`: Planet API key
- `OPENWEATHER_API_KEY`: OpenWeather API key
- `NDVI_THRESHOLD_HEALTHY`: NDVI threshold for healthy crops (default: 0.6)
- `NDVI_THRESHOLD_STRESSED`: NDVI threshold for stressed crops (default: 0.3)
- `CROP_CONFIDENCE_THRESHOLD`: Minimum confidence for crop detection (default: 0.7)

## 🤖 Machine Learning Models

### Crop Classifier
- **Type**: Deep Learning (TensorFlow/Keras)
- **Input**: Spectral bands (Blue, Green, Red, NIR, SWIR) + Vegetation indices
- **Output**: Crop type probabilities
- **Supported Crops**: tea, wheat, maize, sugarcane, potatoes, beans, vegetables, rice, barley, sorghum

### Model Training
To train or retrain the crop classifier, use training data with GPS-labeled fields:

```python
from src.models.crop_classifier import CropClassifier
from src.processing.satellite_processor import SatelliteProcessor

# Prepare training data
# ... load your training dataset ...

# Train model
classifier = CropClassifier()
classifier.train(X, y, epochs=50, batch_size=32)
```

## 📊 Vegetation Indices

CROPSENSUS calculates various vegetation indices:

- **NDVI** (Normalized Difference Vegetation Index): Measures vegetation greenness
- **EVI** (Enhanced Vegetation Index): Improved sensitivity in high biomass regions
- **NDWI** (Normalized Difference Water Index): Measures water content
- **SAVI** (Soil-Adjusted Vegetation Index): Corrects for soil brightness

## 🌍 Supported Regions

CROPSENSUS is designed for Africa but can work globally. Currently optimized for:
- East Africa (Kenya, Tanzania, Uganda, Rwanda)
- West Africa (Nigeria, Ghana)
- Southern Africa (South Africa, Zambia, Malawi)

## 🔒 Security & Privacy

- All GPS coordinates and field data are stored securely
- API endpoints require authentication (to be implemented)
- Ground truth data includes scout verification
- Database connections use encrypted connections

## 🧪 Testing

Run tests:
```bash
pytest tests/
```

## 📝 License

[Add your license here]

## 🙏 Acknowledgments

- Sentinel Hub for Sentinel-2 imagery
- Planet Labs for high-resolution satellite imagery
- USGS for Landsat data
- OpenWeather for weather data

## 📧 Contact

[Add contact information]

## 🗺️ Roadmap

- [ ] Mobile app for field scouts
- [ ] Real-time alerts via SMS/WhatsApp
- [ ] Integration with agricultural IoT sensors
- [ ] Yield prediction models
- [ ] Carbon credit calculations
- [ ] Supply chain integration
- [ ] Multi-language support

---

**Built with ❤️ for African Agriculture**

