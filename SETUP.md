# CROPSENSUS Setup Guide

## Quick Setup

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Create environment file:**
```bash
# Create .env file with your configuration
cat > .env << EOF
DEBUG=false
DATABASE_URL=sqlite:///./cropsensus.db
SENTINELHUB_CLIENT_ID=your_client_id
SENTINELHUB_CLIENT_SECRET=your_client_secret
SENTINELHUB_INSTANCE_ID=your_instance_id
PLANET_API_KEY=your_planet_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
EOF
```

3. **Run the application:**
```bash
python run.py
```

Or:
```bash
python -m src.main
```

Or using uvicorn directly:
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

4. **Access the API:**
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Keys Setup

### Sentinel Hub (Optional but Recommended)
1. Sign up at https://www.sentinel-hub.com/
2. Create a new OAuth client at https://www.sentinel-hub.com/develop/api/
3. Get your Client ID and Client Secret
4. Create an instance and get Instance ID
5. Add to `.env` file

### Planet API (Optional)
1. Sign up at https://www.planet.com/
2. Get API key from https://www.planet.com/explorer/
3. Add to `.env` file

### OpenWeather API (Recommended for Weather Data)
1. Sign up at https://openweathermap.org/
2. Get API key from https://home.openweathermap.org/api_keys
3. Add to `.env` file

### NASA Earthdata (Optional for Landsat)
1. Create account at https://urs.earthdata.nasa.gov/
2. Add credentials to `.env` file

## Database Setup

### Using SQLite (Development)
No additional setup needed. Just set:
```
DATABASE_URL=sqlite:///./cropsensus.db
```

### Using PostgreSQL (Production)
1. Install PostgreSQL
2. Create database:
```bash
createdb cropsensus
```
3. Set connection string in `.env`:
```
DATABASE_URL=postgresql://user:password@localhost/cropsensus
```

## Testing the API

Run the example script:
```bash
python examples/quickstart.py
```

Or test manually with curl:
```bash
# Detect crop
curl -X POST "http://localhost:8000/api/v1/detect" \
  -H "Content-Type: application/json" \
  -d '{
    "latitude": -1.286389,
    "longitude": 36.817223,
    "field_size_meters": 1000
  }'

# Assess health
curl -X POST "http://localhost:8000/api/v1/health" \
  -H "Content-Type: application/json" \
  -d '{
    "latitude": -1.286389,
    "longitude": 36.817223,
    "field_size_meters": 1000
  }'
```

## Troubleshooting

### Import Errors
If you get import errors, make sure you're running from the project root directory:
```bash
cd "/home/kali/Crop Sensus"
```

### Database Errors
- Make sure database URL is correct
- Check database permissions
- For PostgreSQL, ensure database exists

### API Key Errors
- Weather data requires OpenWeather API key
- Satellite imagery requires at least one of: Sentinel Hub, Planet, or NASA Earthdata
- API will still work but some features will be limited

### Model Not Found
The crop classifier model will be created on first use if not present. However, it needs training data to be accurate. For production use, train the model with labeled field data first.

## Next Steps

1. **Train the crop classifier** with your own field data
2. **Collect ground truth data** from field scouts
3. **Configure alerts** for specific conditions
4. **Integrate with your systems** using the API

