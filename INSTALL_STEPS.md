# Installation Steps for Kali Linux

## Current Status
✅ Virtual environment created  
❌ Dependencies not installed (GDAL required)  

## Next Steps

### Option 1: Install Full Dependencies (Recommended if you need satellite imagery)

1. **Install system dependencies:**
```bash
sudo apt update
sudo apt install -y gdal-bin libgdal-dev python3-gdal libgeos-dev libproj-dev python3-dev python3-venv build-essential
```

2. **Activate virtual environment and install Python packages:**
```bash
source venv/bin/activate
export GDAL_VERSION=$(gdal-config --version)
pip install --upgrade pip
pip install -r requirements.txt
```

### Option 2: Install Minimal Dependencies (For testing without satellite features)

If you just want to test the API without satellite imagery processing:

```bash
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements-minimal.txt
```

**Note:** With minimal dependencies, these features won't work:
- Direct satellite imagery processing (`rasterio`, `geopandas`)
- Sentinel Hub integration
- Landsat/Planet processing

But these will still work:
- API endpoints (basic structure)
- Weather data integration
- GPS handling
- ML models (once trained)
- Database operations

## After Installation

1. **Create `.env` file:**
```bash
# Copy example (create manually if .env.example doesn't exist)
cat > .env << 'EOF'
DEBUG=false
DATABASE_URL=sqlite:///./cropsensus.db
OPENWEATHER_API_KEY=your_key_here
EOF
```

2. **Initialize database:**
```bash
source venv/bin/activate
alembic upgrade head
```

3. **Run the server:**
```bash
python run.py
```

4. **Test the API:**
Open http://localhost:8000/docs in your browser

## Quick Commands Reference

```bash
# Activate virtual environment
source venv/bin/activate

# Check if activated (should show venv path)
which python

# Install dependencies
pip install -r requirements.txt

# Run server
python run.py

# Run tests
pytest tests/

# Deactivate virtual environment
deactivate
```

