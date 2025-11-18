#!/bin/bash
# Fix repository issues and complete GDAL installation

set -e

echo "🔧 Fixing repository issues and installing GDAL..."

# Update package list
sudo apt update

# Try to fix missing packages
sudo apt install --fix-missing -y || true

# Install GDAL without libpq-dev if it's causing issues
# We'll install libpq-dev separately or skip it if not critical
sudo apt install -y \
    gdal-bin \
    libgdal-dev \
    python3-gdal \
    libgeos-dev \
    libproj-dev \
    libspatialindex-dev \
    python3-dev \
    python3-venv \
    build-essential \
    pkg-config || echo "Some packages may have issues, continuing..."

# Verify gdal-config is now available
if command -v gdal-config &> /dev/null; then
    echo "✅ GDAL installed successfully!"
    gdal-config --version
else
    echo "⚠️  GDAL still not found. Trying alternative installation..."
    # Try installing just gdal-bin first
    sudo apt install -y gdal-bin
    sudo apt install -y libgdal-dev
fi

echo ""
echo "Now you can install Python requirements:"
echo "  source venv/bin/activate"
echo "  export GDAL_VERSION=\$(gdal-config --version)"
echo "  pip install -r requirements.txt"
echo ""
echo "Or use the minimal requirements (without rasterio):"
echo "  pip install -r requirements-minimal.txt"

