#!/bin/bash
# Install ngrok for CROPSENSUS WhatsApp bot development

set -e

echo "🌐 CROPSENSUS - ngrok Installation Script"
echo "=========================================="
echo ""

# Check if ngrok already exists
if command -v ngrok &> /dev/null; then
    echo "✅ ngrok is already installed!"
    ngrok version
    exit 0
fi

# Check if ngrok exists in current directory
if [ -f "./ngrok" ]; then
    echo "✅ ngrok found in current directory!"
    ./ngrok version
    exit 0
fi

echo "📥 Downloading ngrok..."
echo ""

# Get the download URL for Linux AMD64
DOWNLOAD_URL="https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz"
TAR_FILE="ngrok-v3-stable-linux-amd64.tgz"

# Download ngrok
if wget "$DOWNLOAD_URL" -O "$TAR_FILE" 2>/dev/null || curl -L "$DOWNLOAD_URL" -o "$TAR_FILE" 2>/dev/null; then
    echo "✅ Download complete!"
else
    echo "❌ Failed to download ngrok"
    echo "Please download manually from: https://ngrok.com/download"
    exit 1
fi

# Extract
echo "📦 Extracting..."
tar -xzf "$TAR_FILE"

# Make executable
chmod +x ngrok

# Clean up
rm "$TAR_FILE"

echo ""
echo "✅ ngrok installed successfully!"
echo ""
echo "📋 Next steps:"
echo "   1. Verify installation: ./ngrok version"
echo "   2. Start tunnel: ./ngrok http 8000"
echo "   3. Copy the HTTPS URL (e.g., https://abc123.ngrok.io)"
echo "   4. Update .env: TWILIO_WEBHOOK_URL=https://your-url.ngrok.io/api/v1/whatsapp"
echo "   5. Update Twilio console webhook"
echo ""
echo "📖 For detailed instructions, see: NGROK_SETUP.md"
echo ""

# Test version
./ngrok version

