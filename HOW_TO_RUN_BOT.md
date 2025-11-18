# 🚀 How to Run the WhatsApp Bot

## Quick Start (5 Steps)

### Step 1: Activate Virtual Environment

```bash
cd "/home/kali/Crop Sensus"
source venv/bin/activate
```

### Step 2: Install Dependencies (if needed)

```bash
pip install -r requirements.txt
```

### Step 3: Create `.env` File

Create a `.env` file in the project root:

```bash
cat > .env << EOF
# Basic Configuration
DEBUG=true
API_HOST=0.0.0.0
API_PORT=8000
DATABASE_URL=sqlite:///./cropsensus.db

# Twilio WhatsApp Configuration (REQUIRED for bot)
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_WEBHOOK_URL=http://localhost:8000/api/v1/whatsapp

# Email Configuration (Optional - for email verification)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
FROM_EMAIL=noreply@cropsensus.com

# Optional API Keys (for full functionality)
SENTINELHUB_CLIENT_ID=your_client_id
SENTINELHUB_CLIENT_SECRET=your_client_secret
OPENWEATHER_API_KEY=your_openweather_key
EOF
```

### Step 4: Get Twilio Credentials (First Time Setup)

**Option A: Twilio Sandbox (Free for Testing)**

1. Go to: https://www.twilio.com/
2. Sign up for free account
3. Verify your phone number
4. Go to Console: https://www.twilio.com/console
5. Find **Account SID** and **Auth Token**
6. Go to: **Messaging** → **Try it out** → **Send a WhatsApp message**
7. Click **Get started with the Sandbox**
8. Follow instructions to join sandbox
9. You'll get a WhatsApp number like: `whatsapp:+14155238886`

**Update your `.env` file:**
```env
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token_from_console
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

### Step 5: Run the Server

```bash
python run.py
```

**OR:**

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Started server process
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

---

## 📱 Testing the Bot

### Option 1: Local Testing with ngrok (Recommended)

**Install ngrok:**
```bash
# Download from https://ngrok.com/download
# Or: sudo apt-get install ngrok
```

**In a new terminal:**
```bash
ngrok http 8000
```

**Copy the ngrok URL** (e.g., `https://abc123.ngrok.io`)

**Update `.env` file:**
```env
TWILIO_WEBHOOK_URL=https://abc123.ngrok.io/api/v1/whatsapp
```

**Configure Twilio Webhook:**
1. Go to: https://www.twilio.com/console/phone-numbers
2. Click on your WhatsApp number
3. Scroll to **Messaging** section
4. Set **A MESSAGE COMES IN**:
   ```
   https://abc123.ngrok.io/api/v1/whatsapp
   ```
5. Set method to **POST**
6. Click **Save**

**Test:**
1. Open WhatsApp
2. Send message to Twilio WhatsApp number: `*start`
3. You should receive a welcome message!

---

### Option 2: Test Without Twilio (Mock Mode)

If you don't have Twilio credentials yet, you can test the bot logic:

```bash
python -c "
from src.api.whatsapp_bot import bot
from src.models.database import get_db
db = next(get_db())
response = bot.process_message('*start', '+1234567890', db)
print('Bot Response:')
print(response)
"
```

---

## 🔧 Complete Setup Guide

### 1. Full Environment Setup

**Edit `.env` file with all credentials:**

```env
# Server Configuration
DEBUG=true
API_HOST=0.0.0.0
API_PORT=8000
DATABASE_URL=sqlite:///./cropsensus.db

# Twilio (REQUIRED for WhatsApp bot)
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_WEBHOOK_URL=https://your-domain.com/api/v1/whatsapp

# Email (Optional - for email verification)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
FROM_EMAIL=noreply@cropsensus.com

# Satellite Imagery APIs (Optional)
SENTINELHUB_CLIENT_ID=your_client_id
SENTINELHUB_CLIENT_SECRET=your_client_secret
SENTINELHUB_INSTANCE_ID=your_instance_id

# Weather API (Optional)
OPENWEATHER_API_KEY=your_openweather_key
```

### 2. Install All Dependencies

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Initialize Database

The database will be created automatically on first run, but you can verify:

```bash
python -c "from src.models.database import init_db; init_db(); print('✅ Database initialized')"
```

### 4. Start the Server

```bash
python run.py
```

**Server will run at:** http://localhost:8000

---

## 📋 Verifying Bot is Running

### Check 1: Server is Running

```bash
curl http://localhost:8000/api/v1/whatsapp/test
```

**Expected response:**
```json
{"status": "ok", "message": "WhatsApp bot is ready"}
```

### Check 2: Bot Logic Works

```bash
python -c "
from src.api.whatsapp_bot import bot
from src.models.database import get_db
db = next(get_db())
print('Testing bot commands...')
print('\\n1. Testing *start:')
print(bot.process_message('*start', '+1234567890', db))
"
```

### Check 3: Webhook Endpoint

Visit: http://localhost:8000/docs

Look for `/api/v1/whatsapp` endpoint under "whatsapp" tag.

---

## 🌐 Public Access Setup (Production)

### Option 1: Using ngrok (Quick Testing)

```bash
ngrok http 8000
# Copy HTTPS URL
# Update TWILIO_WEBHOOK_URL in .env
# Update Twilio console webhook
```

### Option 2: Deploy to Server

1. **Deploy to cloud** (AWS, DigitalOcean, Heroku, etc.)
2. **Get public URL** (e.g., `https://api.cropsensus.com`)
3. **Update `.env`:**
   ```env
   TWILIO_WEBHOOK_URL=https://api.cropsensus.com/api/v1/whatsapp
   ```
4. **Update Twilio webhook** to point to your server

---

## 🧪 Testing Bot Commands

Once bot is running, test these commands via WhatsApp:

### 1. Introduction
```
*start
```
**Expected:** Welcome message from "Cropsensus" bot

### 2. Register Land
```
*register LR209/75/1234 John Kipchoge john@email.com
```
**Expected:** Registration confirmation and verification code

### 3. Verify Email
```
*verify 123456
```
**Expected:** Email verified, welcome email sent

### 4. View Map
```
*map LR209/75/1234
```
**Expected:** Map information with Sentinel imagery link and zones

### 5. Check Status
```
*status LR209/75/1234
```
**Expected:** Crop status, health, zones

### 6. Get Update
```
*update LR209/75/1234
```
**Expected:** Full analysis with crop detection and health assessment

### 7. Help
```
*help
```
**Expected:** List of all commands

---

## 🐛 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'twilio'"

**Solution:**
```bash
source venv/bin/activate
pip install twilio
```

### Problem: "No such file or directory: .env"

**Solution:**
Create `.env` file in project root:
```bash
touch .env
# Add configuration (see Step 3 above)
```

### Problem: Bot not responding to WhatsApp messages

**Checklist:**
1. ✅ Server is running (`python run.py`)
2. ✅ Twilio credentials are correct in `.env`
3. ✅ Webhook URL is configured in Twilio Console
4. ✅ Webhook URL is accessible (test with ngrok or public URL)
5. ✅ You've joined Twilio sandbox (for testing)

### Problem: "Invalid webhook URL"

**Solution:**
- Make sure webhook URL starts with `https://` (not `http://`)
- For local testing, use ngrok to get HTTPS URL
- Webhook must be publicly accessible

### Problem: Email not sending

**Solution:**
- Email is optional - bot works without it
- Check email credentials in `.env`
- For Gmail, use App Password (not regular password)
- Bot will show verification code in WhatsApp if email fails

---

## 📊 Monitoring

### Check Logs

The server logs will show:
- Incoming WhatsApp messages
- Bot responses
- Errors

**View logs:**
```bash
# Logs are printed to console when running:
python run.py
```

### Check Database

```bash
python -c "
from src.models.database import get_db, Field
db = next(get_db())
fields = db.query(Field).all()
print(f'Registered fields: {len(fields)}')
for field in fields:
    print(f'  - {field.title_deed_number}: {field.farmer_name}')
"
```

---

## ✅ Quick Checklist

Before running the bot, ensure:

- [ ] Virtual environment is activated
- [ ] Dependencies are installed (`pip install -r requirements.txt`)
- [ ] `.env` file exists with Twilio credentials
- [ ] Twilio account is set up
- [ ] WhatsApp sandbox is joined (for testing)
- [ ] Webhook is configured in Twilio Console
- [ ] Server is running (`python run.py`)
- [ ] Webhook URL is publicly accessible (use ngrok for local)

---

## 🚀 Quick Start Command

**Everything in one command:**

```bash
cd "/home/kali/Crop Sensus" && \
source venv/bin/activate && \
pip install -q -r requirements.txt && \
python run.py
```

Then in another terminal:
```bash
ngrok http 8000
```

Update `.env` with ngrok URL and configure Twilio webhook!

---

**Your bot is now ready! Send `*start` to your Twilio WhatsApp number to test!** 📱🌾

