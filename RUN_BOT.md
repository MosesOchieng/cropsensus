# 🚀 How to Run the CROPSENSUS WhatsApp Bot

## Quick Start

### Step 1: Start the Server

```bash
cd "/home/kali/Crop Sensus"
source venv/bin/activate
python run.py
```

The server will start at: **http://localhost:8000**

---

### Step 2: Test the Bot Locally

**Test Endpoint:**
```
http://localhost:8000/api/v1/whatsapp/test
```

**Expected Response:**
```
✅ WhatsApp Bot is Running!
```

---

## 📱 Full Setup for WhatsApp (Twilio)

### Option 1: Development (Local Testing with ngrok)

#### Step 1: Install ngrok
```bash
# Download from https://ngrok.com/
# Or install:
# On Linux:
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz
tar -xzf ngrok-v3-stable-linux-amd64.tgz
sudo mv ngrok /usr/local/bin/

# Or use snap:
sudo snap install ngrok
```

#### Step 2: Start Your Server
```bash
cd "/home/kali/Crop Sensus"
source venv/bin/activate
python run.py
```

Server runs on: `http://localhost:8000`

#### Step 3: Start ngrok (in another terminal)
```bash
ngrok http 8000
```

You'll get a URL like: `https://abc123.ngrok.io`

#### Step 4: Configure Twilio Webhook

1. Go to: https://www.twilio.com/console
2. Navigate to: **Phone Numbers** → **Manage** → **Active numbers**
3. Click on your WhatsApp number
4. In **Messaging** section:
   - **A MESSAGE COMES IN**: `https://abc123.ngrok.io/api/v1/whatsapp`
   - **Method**: POST
5. Click **Save**

#### Step 5: Test the Bot!

Send a WhatsApp message to your Twilio number:
```
*start
```

You should receive a response from the bot!

---

### Option 2: Production (Deploy to Server)

#### Step 1: Deploy to Server

You need a server with:
- Public IP address
- HTTPS certificate (required by Twilio)
- Port 443 (HTTPS) or 80 (HTTP) open

**Example deployment options:**
- AWS EC2
- DigitalOcean Droplet
- Heroku
- Railway
- Render

#### Step 2: Configure Environment Variables

On your server, create `.env`:
```env
# Twilio WhatsApp Configuration
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_WEBHOOK_URL=https://your-domain.com/api/v1/whatsapp

# Email Configuration (optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
FROM_EMAIL=noreply@cropsensus.com

# Sentinel Hub (for satellite imagery)
SENTINELHUB_CLIENT_ID=your_client_id
SENTINELHUB_CLIENT_SECRET=your_client_secret
SENTINELHUB_INSTANCE_ID=your_instance_id
```

#### Step 3: Start Server

**Using uvicorn directly:**
```bash
source venv/bin/activate
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

**Using gunicorn (production):**
```bash
pip install gunicorn
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

**Using systemd service:**
Create `/etc/systemd/system/cropsensus.service`:
```ini
[Unit]
Description=CROPSENSUS WhatsApp Bot
After=network.target

[Service]
User=www-data
WorkingDirectory=/path/to/Crop Sensus
Environment="PATH=/path/to/Crop Sensus/venv/bin"
ExecStart=/path/to/Crop Sensus/venv/bin/uvicorn src.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable cropsensus
sudo systemctl start cropsensus
```

#### Step 4: Configure Twilio Webhook

Set webhook URL to: `https://your-domain.com/api/v1/whatsapp`

---

## 🧪 Testing the Bot

### Test 1: Check if Bot is Running

**Browser:**
```
http://localhost:8000/api/v1/whatsapp/test
```

**Command line:**
```bash
curl http://localhost:8000/api/v1/whatsapp/test
```

### Test 2: Test Commands (Via WhatsApp)

Send to your Twilio WhatsApp number:

1. **Start:**
   ```
   *start
   ```

2. **Register:**
   ```
   *register LR209/75/1234 John Kipchoge john@email.com
   ```

3. **Verify:**
   ```
   *verify 123456
   ```

4. **Map:**
   ```
   *map LR209/75/1234
   ```

5. **Status:**
   ```
   *status LR209/75/1234
   ```

6. **Update:**
   ```
   *update LR209/75/1234
   ```

---

## 🔧 Troubleshooting

### Issue: Bot not responding

**Check:**
1. Is server running? → `curl http://localhost:8000/api/v1/health`
2. Is webhook URL correct in Twilio?
3. Is ngrok running (if testing locally)?
4. Check server logs for errors

### Issue: "No module named 'twilio'"

**Fix:**
```bash
source venv/bin/activate
pip install twilio python-multipart
```

### Issue: "Form data requires python-multipart"

**Fix:**
```bash
source venv/bin/activate
pip install python-multipart
```

### Issue: Email not sending

**Check:**
1. Email credentials in `.env`
2. SMTP settings correct
3. Check logs for email errors
4. Bot works without email - codes shown in WhatsApp

### Issue: Webhook not receiving messages

**Check:**
1. Twilio webhook URL is correct
2. Server is accessible from internet
3. HTTPS enabled (Twilio requires HTTPS)
4. Check Twilio console logs

---

## 📋 Quick Reference

### Start Server:
```bash
cd "/home/kali/Crop Sensus"
source venv/bin/activate
python run.py
```

### Start with ngrok (for WhatsApp):
```bash
# Terminal 1: Start server
python run.py

# Terminal 2: Start ngrok
ngrok http 8000
```

### Check Bot Status:
```bash
curl http://localhost:8000/api/v1/whatsapp/test
```

### Webhook URL (for Twilio):
```
https://your-ngrok-url.ngrok.io/api/v1/whatsapp
```

### All Endpoints:
- Bot webhook: `POST /api/v1/whatsapp`
- Test endpoint: `GET /api/v1/whatsapp/test`
- Health check: `GET /api/v1/health`
- API docs: `GET /docs`

---

## 🎯 Complete Setup Checklist

- [ ] Server is running (`python run.py`)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Twilio account created
- [ ] Twilio WhatsApp number obtained
- [ ] Webhook configured in Twilio Console
- [ ] ngrok running (if testing locally)
- [ ] Email configured (optional)
- [ ] Sentinel Hub configured (optional, for satellite imagery)
- [ ] Test message sent: `*start`

---

## 🚀 Production Deployment

### Using Docker (Coming Soon)

### Using Systemd Service

1. Create service file: `/etc/systemd/system/cropsensus.service`
2. Enable: `sudo systemctl enable cropsensus`
3. Start: `sudo systemctl start cropsensus`
4. Check: `sudo systemctl status cropsensus`

### Using Supervisor

```ini
[program:cropsensus]
command=/path/to/venv/bin/uvicorn src.main:app --host 0.0.0.0 --port 8000
directory=/path/to/Crop Sensus
user=www-data
autostart=true
autorestart=true
```

---

## ✅ That's It!

Your WhatsApp bot is ready to use! 🎉

**Next Steps:**
1. Start the server
2. Configure Twilio webhook
3. Test with `*start`
4. Start receiving messages from farmers!

---

## 📞 Support

- Check logs: Server console output
- Test endpoint: `/api/v1/whatsapp/test`
- Twilio logs: Twilio Console → Monitor → Logs
- Documentation: See `WHATSAPP_SETUP.md`

