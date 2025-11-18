# 📱 WhatsApp Bot Setup Guide for CROPSENSUS

## Overview

CROPSENSUS now includes a **WhatsApp bot** that makes it easy for farmers to interact with the system using simple text commands on WhatsApp!

---

## 🌾 For Farmers

### How to Use

1. **Send a message to the CROPSENSUS WhatsApp number**
2. **Type commands** to interact
3. **Get instant responses** about your crops

### Available Commands

```
*start          - Welcome message
*register       - Register your land
*status         - Check crop status
*update         - Get latest update
*help           - Show help
*menu           - Show menu
```

### Examples

**Register your land:**
```
*register LR209/75/1234
```

**Check status:**
```
*status LR209/75/1234
```

**Get update:**
```
*update LR209/75/1234
```

---

## 🔧 Setup Instructions

### Step 1: Get Twilio Account

1. Go to: https://www.twilio.com/
2. Sign up for a free account
3. Verify your phone number
4. Go to Console → Get a phone number

### Step 2: Enable WhatsApp in Twilio

1. Log in to Twilio Console
2. Go to: **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Click **Get started with the Sandbox**
4. Follow instructions to join sandbox (for testing)
5. For production, request WhatsApp Business API access

### Step 3: Get Twilio Credentials

1. Go to: https://www.twilio.com/console
2. Find your **Account SID** and **Auth Token**
3. Copy both values

### Step 4: Configure CROPSENSUS

Add to your `.env` file:

```env
# Twilio WhatsApp Configuration
TWILIO_ACCOUNT_SID=your_account_sid_here
TWILIO_AUTH_TOKEN=your_auth_token_here
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886  # Sandbox number
TWILIO_WEBHOOK_URL=https://your-domain.com/api/v1/whatsapp
```

### Step 5: Install Twilio Package

```bash
source venv/bin/activate
pip install twilio
```

### Step 6: Configure Webhook in Twilio

1. Go to Twilio Console → **Phone Numbers** → **Manage** → **Active numbers**
2. Click on your WhatsApp number
3. In **Messaging** section, set **A MESSAGE COMES IN**:
   ```
   https://your-domain.com/api/v1/whatsapp
   ```
4. Set method to **POST**
5. Click **Save**

### Step 7: Test the Bot

Send a WhatsApp message to your Twilio number:
```
*start
```

You should receive a welcome message!

---

## 📋 WhatsApp Bot Endpoints

### Webhook Endpoint
**POST** `/api/v1/whatsapp`

This endpoint receives incoming WhatsApp messages from Twilio.

**Configure in Twilio Console** as the webhook URL.

### Test Endpoint
**GET** `/api/v1/whatsapp/test`

Test if the WhatsApp bot is running.

---

## 💬 Bot Features

### 1. Register Land
```
User: *register LR209/75/1234
Bot: ✅ Land Registered Successfully!
     Title Deed: LR209/75/1234
     County: Nairobi
     ...
```

### 2. Check Status
```
User: *status LR209/75/1234
Bot: 📊 Your Land Status
     Title Deed: LR209/75/1234
     Crop Detected: Maize
     Health Status: Healthy
     ...
```

### 3. Get Update
```
User: *update LR209/75/1234
Bot: 🔄 Update Requested
     Your update is being processed...
```

### 4. Help
```
User: *help
Bot: 📚 CROPSENSUS WhatsApp Bot Help
     Available Commands:
     *register [TITLE_DEED]
     *status [TITLE_DEED]
     ...
```

---

## 🎯 Use Cases

### For Farmers:
- **Easy Registration**: Just send title deed number
- **Quick Status Check**: Get crop info instantly
- **Automatic Updates**: Receive alerts about crop health
- **No App Needed**: Works on any phone with WhatsApp
- **Simple Commands**: Easy to remember and use

### Benefits:
✅ **Simple**: No need to download apps or learn complex interfaces
✅ **Accessible**: Works on any smartphone with WhatsApp
✅ **Instant**: Get responses immediately
✅ **Free**: WhatsApp messages are free
✅ **Familiar**: Uses familiar WhatsApp interface

---

## 🔐 Security

### Request Validation (Recommended)

In production, validate Twilio requests:

```python
from twilio.request_validator import RequestValidator

validator = RequestValidator(settings.TWILIO_AUTH_TOKEN)
is_valid = validator.validate(
    request.url,
    request.form,
    request.headers.get('X-Twilio-Signature', '')
)
```

---

## 📱 Twilio Sandbox vs Production

### Sandbox (Testing)
- Free for testing
- Join sandbox by sending code to Twilio
- Limited to sandbox users
- Good for development

### Production
- Request WhatsApp Business API access
- Need to verify business
- Can send to any WhatsApp number
- Requires approval process

---

## 🛠️ Development

### Test Locally with ngrok

1. **Install ngrok:**
   ```bash
   # Download from https://ngrok.com/
   # Or: brew install ngrok / apt-get install ngrok
   ```

2. **Start your server:**
   ```bash
   python run.py
   ```

3. **Start ngrok:**
   ```bash
   ngrok http 8000
   ```

4. **Copy ngrok URL:**
   ```
   https://abc123.ngrok.io
   ```

5. **Set webhook in Twilio:**
   ```
   https://abc123.ngrok.io/api/v1/whatsapp
   ```

6. **Test:** Send WhatsApp message to Twilio number!

---

## 📊 Command Flow

### Registration Flow:
```
Farmer: *register LR209/75/1234
   ↓
Bot: Validates title deed format
   ↓
Bot: Looks up GPS coordinates
   ↓
Bot: Registers field in database
   ↓
Bot: Confirms registration ✅
```

### Status Check Flow:
```
Farmer: *status LR209/75/1234
   ↓
Bot: Finds field in database
   ↓
Bot: Gets latest detection & health
   ↓
Bot: Formats status message
   ↓
Bot: Sends status to farmer 📊
```

---

## 🚀 Quick Start

1. **Add Twilio credentials to `.env`**
2. **Install twilio package:** `pip install twilio`
3. **Configure webhook in Twilio Console**
4. **Send *start to test!**

---

## 📞 Support

- **Twilio Docs**: https://www.twilio.com/docs/whatsapp
- **WhatsApp Business API**: https://www.twilio.com/whatsapp
- **CROPSENSUS Support**: support@cropsensus.com

---

## ✅ Benefits for Farmers

✅ **No App Installation** - Just use WhatsApp  
✅ **Simple Commands** - Easy to remember  
✅ **Instant Responses** - Get info immediately  
✅ **Free to Use** - WhatsApp is free  
✅ **Works Anywhere** - Any phone with WhatsApp  
✅ **Multilingual** - Can be extended to support multiple languages  

---

Your WhatsApp bot is ready to help farmers! 📱🌾

