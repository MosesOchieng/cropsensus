# 🚀 Quick Start: Run the WhatsApp Bot

## ⚡ Fastest Way to Start (3 Commands)

```bash
# 1. Activate virtual environment
cd "/home/kali/Crop Sensus"
source venv/bin/activate

# 2. Start the server
python run.py
```

**That's it!** The server will start at http://localhost:8000

---

## 📱 To Use WhatsApp Bot (You Need Twilio)

### Step 1: Add Twilio Credentials to `.env`

Edit your `.env` file and add:

```env
# Twilio WhatsApp Configuration (REQUIRED for bot)
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_WEBHOOK_URL=http://localhost:8000/api/v1/whatsapp
```

### Step 2: Get Twilio Credentials

1. **Sign up for Twilio**: https://www.twilio.com/
2. **Get Account SID & Auth Token**: https://www.twilio.com/console
3. **Join WhatsApp Sandbox**: 
   - Go to: Messaging → Try it out → Send a WhatsApp message
   - Click "Get started with the Sandbox"
   - Follow instructions to join
   - You'll get a WhatsApp number like: `whatsapp:+14155238886`

### Step 3: Configure Webhook (For Testing Locally)

**Use ngrok to expose your local server:**

```bash
# In a new terminal
ngrok http 8000
```

**Copy the ngrok URL** (e.g., `https://abc123.ngrok.io`)

**Update `.env`:**
```env
TWILIO_WEBHOOK_URL=https://abc123.ngrok.io/api/v1/whatsapp
```

**Configure Twilio:**
1. Go to: https://www.twilio.com/console/phone-numbers
2. Click your WhatsApp number
3. Set **A MESSAGE COMES IN**: `https://abc123.ngrok.io/api/v1/whatsapp`
4. Method: **POST**
5. Save

### Step 4: Test the Bot

1. Open WhatsApp
2. Send message to Twilio number: `*start`
3. You should receive a welcome message!

---

## 🧪 Testing Without Twilio (Mock Mode)

If you don't have Twilio yet, you can test the bot logic:

```bash
source venv/bin/activate
python -c "
from src.api.whatsapp_bot import bot
from src.models.database import get_db
db = next(get_db())
print('Testing bot...')
print(bot.process_message('*start', '+1234567890', db))
"
```

---

## 📋 Complete Command List

**Run server:**
```bash
source venv/bin/activate
python run.py
```

**Or use the script:**
```bash
./run_bot.sh
```

**Test bot endpoint:**
```bash
curl http://localhost:8000/api/v1/whatsapp/test
```

**View API docs:**
Open: http://localhost:8000/docs

---

## ✅ What You Need

### Required:
- ✅ Python virtual environment activated
- ✅ Dependencies installed (`pip install -r requirements.txt`)
- ✅ Server running (`python run.py`)

### For WhatsApp Bot:
- ✅ Twilio account
- ✅ Twilio credentials in `.env`
- ✅ Webhook configured (use ngrok for local testing)

### Optional:
- 📧 Email configuration (for email verification)
- 🛰️ Sentinel Hub API (for satellite imagery)
- 🌦️ OpenWeather API (for weather data)

---

## 🎯 Bot Commands

Once running, farmers can use:

```
*start          - Bot introduction
*register       - Register land
*verify         - Verify email
*map            - View land map
*status         - Check crop status
*update         - Get latest update
*help           - Show help
*menu           - Show menu
```

---

## 🔗 Useful Links

- **Server**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **WhatsApp Endpoint**: http://localhost:8000/api/v1/whatsapp
- **Test Endpoint**: http://localhost:8000/api/v1/whatsapp/test

---

## 📚 More Info

See `HOW_TO_RUN_BOT.md` for detailed setup instructions.

---

**Ready to run? Just do:**
```bash
source venv/bin/activate && python run.py
```

**Then configure Twilio webhook to connect WhatsApp!** 📱🌾

