# Adding Your Sentinel Hub Credentials

## ✅ Instance ID Added!

Your Sentinel Hub Instance ID has been configured:
```
c43d6128-88e7-4ce2-9495-8234e29c3371
```

## ⚠️ Still Needed: Client ID & Secret

To complete the setup, you need to add your **Client ID** and **Client Secret**.

### Step 1: Get Client ID & Secret

1. Go to: https://www.sentinel-hub.com/
2. Log in to your account
3. Go to: https://www.sentinel-hub.com/develop/api/
4. Click **"OAuth clients"**
5. If you don't have one, click **"Create new OAuth client"**
   - Name: CROPSENSUS (or any name)
   - Redirect URI: `https://www.sentinel-hub.com/auth/callback` (default)
   - Click **"Create"**
6. Copy your **Client ID** and **Client Secret**

### Step 2: Add to .env File

Edit your `.env` file:

```bash
nano .env
# or
vim .env
# or use any text editor
```

Add your credentials:
```env
SENTINELHUB_CLIENT_ID=your_client_id_here
SENTINELHUB_CLIENT_SECRET=your_client_secret_here
SENTINELHUB_INSTANCE_ID=c43d6128-88e7-4ce2-9495-8234e29c3371
```

### Step 3: Verify Configuration

```bash
source venv/bin/activate
python -c "from config import settings; print('Instance ID:', settings.SENTINELHUB_INSTANCE_ID); print('Client ID:', 'Set' if settings.SENTINELHUB_CLIENT_ID else 'Not set')"
```

### Step 4: Test Connection

```bash
python test_sentinel.py
```

If everything is configured correctly, you should see:
```
✅ SUCCESS! API connection working
```

---

## Quick Edit Command

To quickly add credentials to .env:

```bash
# Edit .env file
nano .env

# Add these lines (replace with your actual credentials):
SENTINELHUB_CLIENT_ID=your_actual_client_id
SENTINELHUB_CLIENT_SECRET=your_actual_client_secret
SENTINELHUB_INSTANCE_ID=c43d6128-88e7-4ce2-9495-8234e29c3371
```

---

## What You Have Now

✅ **Instance ID**: `c43d6128-88e7-4ce2-9495-8234e29c3371`  
⏳ **Client ID**: Need to add  
⏳ **Client Secret**: Need to add  

Once all three are configured, Sentinel Hub will work automatically! 🛰️

