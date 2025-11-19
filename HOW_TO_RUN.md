# 🚀 How to Run CROPSENSUS

Complete guide to running the CROPSENSUS application.

## 📋 Prerequisites

1. **Python 3.8+** (Python 3.13 recommended)
2. **Virtual environment** activated
3. **Dependencies installed**
4. **`.env` file** configured (optional, but recommended for full features)

## 🎯 Quick Start (Easiest Method)

### Option 1: Using the Run Script (Recommended)

```bash
# Navigate to project directory
cd "/home/kali/Crop Sensus"

# Activate virtual environment
source venv/bin/activate

# Run the application
python run.py
```

The server will start at:
- **Main App**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Landing Page**: http://localhost:8000/
- **API Welcome**: http://localhost:8000/api

### Option 2: Using the WhatsApp Bot Script

If you want to run with WhatsApp bot support:

```bash
# Navigate to project directory
cd "/home/kali/Crop Sensus"

# Run the bot script (it will check everything and start the server)
bash run_bot.sh
```

This script will:
- ✅ Check/activate virtual environment
- ✅ Check/install dependencies
- ✅ Create `.env` file if missing
- ✅ Initialize database
- ✅ Start the server

### Option 3: Direct Uvicorn Command

```bash
# Activate virtual environment
source venv/bin/activate

# Run with uvicorn directly
uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## 🔧 Configuration

### 1. Environment Variables (`.env` file)

Create a `.env` file in the project root (or copy from `.env.template`):

```bash
# Application
DEBUG=true
API_HOST=0.0.0.0
API_PORT=8000

# Database
DATABASE_URL=sqlite:///./cropsensus.db

# Sentinel Hub (Optional - for satellite imagery)
SENTINELHUB_CLIENT_ID=your_client_id
SENTINELHUB_CLIENT_SECRET=your_client_secret
SENTINELHUB_INSTANCE_ID=your_instance_id

# Weather API (Optional)
OPENWEATHER_API_KEY=your_api_key

# Twilio WhatsApp (Required for WhatsApp bot)
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_WEBHOOK_URL=http://localhost:8000/api/v1/whatsapp

# Email (Optional - for verification codes)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
FROM_EMAIL=noreply@cropsensus.com
```

### 2. Initialize Database

The database is automatically initialized on startup, but you can also do it manually:

```bash
python -c "from src.models.database import init_db; init_db()"
```

## 🌐 Accessing the Application

Once running, access:

### Web Interface
- **Landing Page**: http://localhost:8000/
- **For Farmers Page**: http://localhost:8000/for-farmers
- **API Welcome Page**: http://localhost:8000/api
- **Farmer Dashboard**: http://localhost:8000/my-land/{title_deed_number}/view

### API Documentation
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### API Endpoints
- **Base URL**: http://localhost:8000/api/v1
- **WhatsApp Webhook**: http://localhost:8000/api/v1/whatsapp
- **Health Check**: http://localhost:8000/api/v1/health

## 📱 Running with WhatsApp Bot

To enable the WhatsApp bot:

1. **Get Twilio credentials**:
   - Sign up at https://www.twilio.com
   - Get Account SID and Auth Token
   - Set up WhatsApp Sandbox

2. **Configure `.env`**:
   ```bash
   TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxx
   TWILIO_AUTH_TOKEN=your_auth_token
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   ```

3. **Expose your server** (for webhook):
   - Option A: Use ngrok:
     ```bash
     ngrok http 8000
     # Copy the ngrok URL (e.g., https://abc123.ngrok.io)
     ```
   - Option B: Deploy to a public server

4. **Update webhook URL**:
   ```bash
   # In .env file
   TWILIO_WEBHOOK_URL=https://your-ngrok-url.ngrok.io/api/v1/whatsapp
   ```

5. **Configure in Twilio Console**:
   - Go to Twilio Console → Messaging → WhatsApp Sandbox
   - Set webhook URL to your public URL

6. **Start the server**:
   ```bash
   python run.py
   ```

## 🛠️ Troubleshooting

### Port Already in Use

If port 8000 is busy:

```bash
# Option 1: Change port in .env
API_PORT=8001

# Option 2: Kill the process using port 8000
lsof -ti:8000 | xargs kill -9
```

### Database Errors

```bash
# Delete and recreate database
rm cropsensus.db
python -c "from src.models.database import init_db; init_db()"
```

### Missing Dependencies

```bash
# Install all dependencies
pip install -r requirements.txt

# Or minimal installation (without heavy ML/geospatial libs)
pip install -r requirements-minimal.txt
```

### Virtual Environment Issues

```bash
# Recreate virtual environment
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 🎯 Running in Production

For production deployment:

1. **Set `DEBUG=false`** in `.env`
2. **Use a production database** (PostgreSQL recommended)
3. **Use a process manager** like `gunicorn` or `systemd`
4. **Set up reverse proxy** (nginx)
5. **Enable HTTPS**
6. **Set proper CORS origins**

### Production Example with Gunicorn

```bash
pip install gunicorn
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 📝 Testing the Application

### Test API Endpoints

```bash
# Health check
curl http://localhost:8000/api/v1/health

# Test registration
curl -X POST http://localhost:8000/api/v1/farmer/register-by-title-deed \
  -H "Content-Type: application/json" \
  -d '{"title_deed_number": "LR12345"}'
```

### Test WhatsApp Bot

Send a WhatsApp message to your Twilio number:
- `start` - Welcome message
- `register` - Register your land
- `status` - Check crop status
- `help` - Show commands

## 🚀 Quick Commands Summary

```bash
# Start server (simple)
python run.py

# Start with WhatsApp bot setup
bash run_bot.sh

# Initialize database
python -c "from src.models.database import init_db; init_db()"

# Run tests
pytest

# Check server health
curl http://localhost:8000/api/v1/health
```

## 📚 Additional Resources

- **Full Setup Guide**: See `SETUP.md`
- **WhatsApp Bot Guide**: See `WHATSAPP_SETUP.md`
- **Sentinel Hub Setup**: See `SENTINEL_SETUP.md`
- **Farmer Guide**: See `FARMER_GUIDE.md`
- **API Documentation**: http://localhost:8000/docs (when running)

## ⚠️ Important Notes

1. **First Run**: Database will be automatically created on first startup
2. **API Keys**: Some features require API keys (Sentinel Hub, Twilio, Weather)
3. **Virtual Environment**: Always activate venv before running
4. **Ports**: Default is 8000, but can be changed in `.env`
5. **Database**: SQLite by default, but PostgreSQL recommended for production

---

**Need Help?** Check the documentation files or visit http://localhost:8000/docs when the server is running.

