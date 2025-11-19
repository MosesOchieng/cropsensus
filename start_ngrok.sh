#!/bin/bash
# Quick script to start ngrok tunnel for CROPSENSUS

echo "🌐 Starting ngrok tunnel for CROPSENSUS..."
echo ""

# Check if ngrok exists
if [ ! -f "./ngrok" ] && ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok not found!"
    echo ""
    echo "Please install ngrok first:"
    echo "   bash install_ngrok.sh"
    echo ""
    echo "Or see NGROK_SETUP.md for instructions"
    exit 1
fi

# Check if server is running on port 8000
if ! curl -s http://localhost:8000/api/v1/health > /dev/null 2>&1; then
    echo "⚠️  WARNING: CROPSENSUS server doesn't seem to be running on port 8000"
    echo ""
    echo "Please start the server first in another terminal:"
    echo "   cd \"/home/kali/Crop Sensus\""
    echo "   source venv/bin/activate"
    echo "   python run.py"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

echo "📡 Forwarding to: http://localhost:8000"
echo ""
echo "💡 Tips:"
echo "   - Copy the HTTPS URL (starts with https://)"
echo "   - Update .env: TWILIO_WEBHOOK_URL=https://your-url.ngrok.io/api/v1/whatsapp"
echo "   - Update Twilio console webhook"
echo "   - Monitor requests at: http://127.0.0.1:4040"
echo ""
echo "Press Ctrl+C to stop ngrok"
echo ""

# Start ngrok
if [ -f "./ngrok" ]; then
    ./ngrok http 8000
else
    ngrok http 8000
fi

