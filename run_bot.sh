#!/bin/bash
# Quick script to run the WhatsApp bot

echo "🌾 CROPSENSUS WhatsApp Bot - Quick Start"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
if ! python -c "import fastapi" 2>/dev/null; then
    echo "📦 Installing dependencies..."
    pip install -r requirements.txt
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found!"
    echo "Creating .env file from template..."
    if [ -f ".env.template" ]; then
        cp .env.template .env
        echo "✅ Created .env file. Please edit it with your credentials!"
    else
        echo "❌ .env.template not found. Creating basic .env..."
        cat > .env << EOF
DEBUG=true
API_HOST=0.0.0.0
API_PORT=8000
DATABASE_URL=sqlite:///./cropsensus.db

# Twilio WhatsApp Configuration (REQUIRED for bot)
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_WEBHOOK_URL=http://localhost:8000/api/v1/whatsapp

# Email Configuration (Optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=
EMAIL_PASSWORD=
FROM_EMAIL=noreply@cropsensus.com
EOF
        echo "✅ Created basic .env file. Please edit it with your Twilio credentials!"
    fi
fi

# Check Twilio credentials
if grep -q "your_account_sid_here" .env 2>/dev/null; then
    echo ""
    echo "⚠️  WARNING: Please configure Twilio credentials in .env file!"
    echo "   Edit .env and add:"
    echo "   - TWILIO_ACCOUNT_SID"
    echo "   - TWILIO_AUTH_TOKEN"
    echo "   - TWILIO_WHATSAPP_NUMBER"
    echo ""
    echo "   See HOW_TO_RUN_BOT.md for instructions"
    echo ""
fi

# Initialize database
echo "🗄️  Initializing database..."
python -c "from src.models.database import init_db; init_db()" 2>/dev/null

# Start server
echo ""
echo "🚀 Starting CROPSENSUS server..."
echo "   API: http://localhost:8000"
echo "   Docs: http://localhost:8000/docs"
echo "   WhatsApp endpoint: http://localhost:8000/api/v1/whatsapp"
echo ""
echo "   To test locally with WhatsApp, use ngrok:"
echo "   1. In another terminal: ngrok http 8000"
echo "   2. Copy the ngrok URL"
echo "   3. Update TWILIO_WEBHOOK_URL in .env"
echo "   4. Configure webhook in Twilio Console"
echo ""
echo "   Press Ctrl+C to stop"
echo ""

python run.py

