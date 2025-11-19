# 🌐 ngrok Setup Guide for CROPSENSUS

Complete guide to installing and configuring ngrok to expose your CROPSENSUS server for WhatsApp webhooks.

## 📋 What is ngrok?

ngrok creates a secure tunnel from the internet to your local machine, allowing external services (like Twilio) to send webhooks to your local server during development.

## 🚀 Quick Installation (Kali Linux)

### Method 1: Direct Download (No sudo required)

```bash
cd "/home/kali/Crop Sensus"

# Download ngrok
wget https://bin.equinox.io/c/bNyj1mQVY4c/ngrok-v3-stable-linux-amd64.tgz

# Extract
tar -xzf ngrok-v3-stable-linux-amd64.tgz

# Make executable
chmod +x ngrok

# Move to a location in your PATH (or keep in project directory)
# Option A: Keep in project (recommended for first-time users)
mv ngrok ./ngrok

# Option B: Install system-wide (requires sudo)
# sudo mv ngrok /usr/local/bin/ngrok

# Clean up
rm ngrok-v3-stable-linux-amd64.tgz
```

### Method 2: Using Snap (if snap is installed)

```bash
sudo snap install ngrok
```

### Method 3: Using Official Repository (requires sudo)

```bash
# Add ngrok repository
curl -s https://ngrok-agent.s3.amazonaws.com/ngrok.asc | sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null
echo "deb https://ngrok-agent.s3.amazonaws.com buster main" | sudo tee /etc/apt/sources.list.d/ngrok.list

# Update and install
sudo apt update
sudo apt install ngrok -y
```

## ✅ Verify Installation

```bash
# Check if ngrok is installed
ngrok version

# Or if you kept it in project directory
./ngrok version
```

## 🔑 Optional: Sign Up for ngrok (Free)

While ngrok works without an account, signing up gives you:
- **Custom domains**
- **Longer session times**
- **More connections**
- **Better performance**

**Sign up:** https://dashboard.ngrok.com/signup

**After signup, get your authtoken:**
```bash
# Login to ngrok
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

Your authtoken is available at: https://dashboard.ngrok.com/get-started/your-authtoken

## 🚀 Using ngrok with CROPSENSUS

### Step 1: Start Your CROPSENSUS Server

In one terminal:

```bash
cd "/home/kali/Crop Sensus"
source venv/bin/activate
python run.py
```

Your server should be running at: `http://localhost:8000`

### Step 2: Start ngrok Tunnel

In **another terminal**:

```bash
cd "/home/kali/Crop Sensus"

# If ngrok is in project directory
./ngrok http 8000

# Or if installed system-wide
ngrok http 8000
```

You'll see output like:
```
ngrok                                                                               

Session Status                online
Account                       Your Name (Plan: Free)
Version                       3.x.x
Region                        United States (us)
Latency                       45ms
Web Interface                 http://127.0.0.1:4040
Forwarding                    https://abc123def456.ngrok-free.app -> http://localhost:8000

Connections                   ttl     opn     rt1     rt5     p50     p90
                              0       0       0.00    0.00    0.00    0.00
```

**Important:** Copy the HTTPS URL (e.g., `https://abc123def456.ngrok-free.app`)

### Step 3: Update CROPSENSUS Configuration

Edit your `.env` file:

```bash
nano .env
# or
vim .env
```

Update the webhook URL:
```env
TWILIO_WEBHOOK_URL=https://abc123def456.ngrok-free.app/api/v1/whatsapp
```

**Important:** 
- Use the **HTTPS** URL (not HTTP)
- Add `/api/v1/whatsapp` at the end
- The URL changes every time you restart ngrok (unless you have a paid plan)

### Step 4: Configure Twilio Webhook

1. Go to: https://www.twilio.com/console
2. Navigate to: **Messaging** → **Try it out** → **Send a WhatsApp message**
3. Or go to: **Phone Numbers** → **Manage** → **Active numbers** → Click your WhatsApp number
4. In the **Messaging** section:
   - **A MESSAGE COMES IN**: `https://abc123def456.ngrok-free.app/api/v1/whatsapp`
   - **HTTP Method**: POST
5. Click **Save**

### Step 5: Test!

1. Keep both terminals running:
   - Terminal 1: CROPSENSUS server (`python run.py`)
   - Terminal 2: ngrok tunnel (`ngrok http 8000`)

2. Open WhatsApp on your phone

3. Send a message to your Twilio WhatsApp number:
   ```
   start
   ```

4. You should receive a response from the bot!

## 🔍 Monitoring Requests

ngrok provides a web interface to monitor all requests:

**Access:** http://127.0.0.1:4040

This shows:
- All incoming requests
- Request/response data
- Status codes
- Timing information

**Useful for debugging!**

## 🛠️ Advanced Usage

### Run ngrok in Background

```bash
# Run in background
nohup ./ngrok http 8000 > ngrok.log 2>&1 &

# View log
tail -f ngrok.log

# Stop
pkill ngrok
```

### Use Custom Domain (Paid Plans)

```bash
ngrok http 8000 --domain=your-custom-domain.ngrok.io
```

### Expose on Different Port

```bash
# If your server runs on port 8001
ngrok http 8001
```

### Region Selection

```bash
# Choose specific region (us, eu, ap, au, sa, jp, in)
ngrok http 8000 --region=eu
```

## 📝 Quick Reference Script

Create a helper script: `start_ngrok.sh`

```bash
#!/bin/bash
echo "🌐 Starting ngrok tunnel for CROPSENSUS..."
echo "📡 Forwarding to: http://localhost:8000"
echo ""
./ngrok http 8000
```

Make it executable:
```bash
chmod +x start_ngrok.sh
```

Run:
```bash
./start_ngrok.sh
```

## ⚠️ Important Notes

1. **ngrok URL Changes**: Each time you restart ngrok, you get a new URL. You must update:
   - Your `.env` file
   - Twilio webhook configuration

2. **Keep ngrok Running**: The tunnel only works while ngrok is running. If you close it, Twilio can't reach your server.

3. **Free Plan Limitations**:
   - Session timeout after 2 hours of inactivity
   - Limited connections per minute
   - Random URLs

4. **HTTPS Required**: Twilio requires HTTPS for webhooks. ngrok automatically provides this.

5. **Localhost Only**: ngrok forwards to `localhost:8000`. Make sure your server is running there.

## 🐛 Troubleshooting

### ngrok command not found

```bash
# Make sure ngrok is executable
chmod +x ngrok

# Or use full path
/path/to/ngrok http 8000
```

### Connection refused

```bash
# Make sure CROPSENSUS server is running
curl http://localhost:8000/api/v1/health

# Check port 8000 is not in use
lsof -i:8000
```

### Twilio webhook not working

1. **Check ngrok is running**: Visit http://127.0.0.1:4040
2. **Verify URL**: Make sure it's HTTPS, not HTTP
3. **Check endpoint**: URL should end with `/api/v1/whatsapp`
4. **Test endpoint directly**: 
   ```bash
   curl -X POST https://your-ngrok-url.ngrok.io/api/v1/whatsapp/test
   ```
5. **Check Twilio console**: Verify webhook URL is correct

### ngrok free plan limitations

If you hit rate limits, consider:
- Signing up for a free account (better limits)
- Upgrading to a paid plan
- Using a different tunneling service (localtunnel, serveo, etc.)

## 🔄 Complete Workflow

```bash
# Terminal 1: Start CROPSENSUS
cd "/home/kali/Crop Sensus"
source venv/bin/activate
python run.py

# Terminal 2: Start ngrok
cd "/home/kali/Crop Sensus"
./ngrok http 8000

# Copy ngrok HTTPS URL
# Update .env: TWILIO_WEBHOOK_URL=https://your-url.ngrok.io/api/v1/whatsapp
# Update Twilio console webhook
# Test via WhatsApp!
```

## 📚 Resources

- **ngrok Docs**: https://ngrok.com/docs
- **ngrok Dashboard**: https://dashboard.ngrok.com
- **Twilio Webhooks**: https://www.twilio.com/docs/usage/webhooks

---

**Need Help?** Check the ngrok web interface at http://127.0.0.1:4040 for request details!

