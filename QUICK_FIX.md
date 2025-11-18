# Quick Fix for GDAL Installation Issue

## The Problem
The `libpq-dev` package failed to fetch (404 error), which prevented complete GDAL installation.

## Solution Options

### Option 1: Install GDAL without libpq-dev (Recommended)

The `libpq-dev` package is for PostgreSQL development. If you're using SQLite or don't need PostgreSQL, you can skip it:

```bash
# Install GDAL without libpq-dev
sudo apt install --fix-missing -y gdal-bin libgdal-dev python3-gdal libgeos-dev libproj-dev python3-dev build-essential

# Verify installation
gdal-config --version
```

### Option 2: Use Minimal Requirements (Fastest)

Skip geospatial packages entirely and use the minimal requirements:

```bash
source venv/bin/activate
pip install -r requirements-minimal.txt
```

This will install all core functionality except:
- `rasterio` (geospatial raster I/O)
- `geopandas` (geospatial dataframes)
- `sentinelhub` (Sentinel satellite imagery)
- `planet` (Planet satellite imagery)

**The API will still work** for:
- ✅ Weather data
- ✅ GPS handling
- ✅ ML models
- ✅ Database operations
- ✅ All API endpoints

### Option 3: Fix PostgreSQL Repository Issue

If you need PostgreSQL support:

```bash
# Update package lists
sudo apt update

# Install PostgreSQL dev libraries
sudo apt install -y postgresql-dev libpq-dev

# Then install GDAL
sudo apt install -y gdal-bin libgdal-dev python3-gdal
```

## Recommended: Use Minimal Requirements First

Since you just want to get started, I recommend:

```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Install minimal requirements (no GDAL needed)
pip install -r requirements-minimal.txt

# 3. Create .env file
cat > .env << 'EOF'
DEBUG=false
DATABASE_URL=sqlite:///./cropsensus.db
OPENWEATHER_API_KEY=your_key_here
EOF

# 4. Initialize database
alembic upgrade head

# 5. Run the server
python run.py
```

You can add GDAL and satellite features later when needed!

## Test if GDAL is installed

```bash
gdal-config --version
```

If this works, you can install full requirements:
```bash
source venv/bin/activate
export GDAL_VERSION=$(gdal-config --version)
pip install -r requirements.txt
```

