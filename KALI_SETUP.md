# Kali Linux Setup Guide

Kali Linux has specific requirements for geospatial libraries. Follow these steps:

## 1. Install System Dependencies

```bash
# Install GDAL and other geospatial libraries
sudo apt update
sudo apt install -y \
    gdal-bin \
    libgdal-dev \
    python3-gdal \
    libgeos-dev \
    libproj-dev \
    libspatialindex-dev

# Install Python development tools
sudo apt install -y \
    python3-dev \
    python3-venv \
    build-essential \
    pkg-config
```

## 2. Set GDAL Version (if needed)

```bash
# Check GDAL version
gdal-config --version

# Export GDAL version for pip (replace with your version)
export GDAL_VERSION=$(gdal-config --version)
```

## 3. Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## 4. Upgrade pip

```bash
pip install --upgrade pip
```

## 5. Install Python Dependencies

```bash
# Install GDAL Python bindings first (if available)
pip install gdal 2>&1 || echo "GDAL may need system package"

# Install other dependencies
pip install -r requirements.txt
```

## Alternative: Install GDAL via system package

If `pip install rasterio` fails, you can use the system GDAL:

```bash
# Install system python3-gdal
sudo apt install python3-gdal

# Then create a symlink or use the system package
# Modify requirements.txt to skip rasterio and use system gdal
```

## Troubleshooting

### Error: "GDAL API version must be specified"
```bash
# Set GDAL_VERSION environment variable
export GDAL_VERSION=$(gdal-config --version)
export GDAL_CONFIG=/usr/bin/gdal-config

# Then try installing again
pip install rasterio
```

### Error: "No module named 'osgeo'"
This means GDAL Python bindings aren't installed. Try:
```bash
sudo apt install python3-gdal
```

### If installation still fails
You can temporarily comment out `rasterio` and `geopandas` in `requirements.txt` if you don't need them immediately for basic functionality.

## Quick Install Script

```bash
#!/bin/bash
# Run as root or with sudo for system packages
sudo apt update && \
sudo apt install -y gdal-bin libgdal-dev python3-gdal libgeos-dev libproj-dev python3-dev python3-venv build-essential && \
python3 -m venv venv && \
source venv/bin/activate && \
export GDAL_VERSION=$(gdal-config --version) && \
pip install --upgrade pip && \
pip install -r requirements.txt
```

