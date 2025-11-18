# 📧 Email Service Setup for CROPSENSUS

## Overview

CROPSENSUS uses email to:
- Send verification codes during registration
- Send welcome emails with map links
- Notify farmers of updates

---

## 🔧 Email Configuration

### Option 1: Gmail (Recommended for Testing)

1. **Enable "Less Secure App Access"** (or use App Password)
   - Go to: https://myaccount.google.com/security
   - Enable 2-Step Verification
   - Generate App Password: https://myaccount.google.com/apppasswords

2. **Add to .env file:**
```env
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USER=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
FROM_EMAIL=noreply@cropsensus.com
```

### Option 2: Other SMTP Servers

**For SendGrid:**
```env
SMTP_SERVER=smtp.sendgrid.net
SMTP_PORT=587
EMAIL_USER=apikey
EMAIL_PASSWORD=your-sendgrid-api-key
```

**For AWS SES:**
```env
SMTP_SERVER=email-smtp.us-east-1.amazonaws.com
SMTP_PORT=587
EMAIL_USER=your-access-key
EMAIL_PASSWORD=your-secret-key
```

---

## 📋 Email Features

### 1. Verification Email
**Sent when:** Farmer registers with email
**Contains:**
- 6-digit verification code
- Title deed number
- Instructions
- Expires in 5 minutes

### 2. Welcome Email
**Sent when:** Email is verified
**Contains:**
- Welcome message
- Map link to view land
- WhatsApp commands
- Dashboard link

---

## ✅ Testing Email

**Without Email Setup:**
- System will still work
- Verification code shown in WhatsApp response
- Farmers can verify manually

**With Email Setup:**
- Emails sent automatically
- Better user experience
- Professional notifications

---

## 📝 Email Templates

### Verification Email Template:
```
Subject: CROPSENSUS - Verify Your Registration

🌾 Welcome to CROPSENSUS!

Dear [Name],

Your verification code is: [CODE]

Title Deed: [TITLE_DEED]

This code will expire in 5 minutes.
```

### Welcome Email Template:
```
Subject: CROPSENSUS - Registration Complete!

🌾 Welcome to CROPSENSUS!

Dear [Name],

Your land has been successfully registered and verified!

Title Deed: [TITLE_DEED]

🎉 What's Next?

1. View Your Land Map: [MAP_URL]
2. Use WhatsApp Bot: *start
3. Access Your Dashboard: [DASHBOARD_URL]
```

---

## 🔐 Security Notes

- Verification codes expire in 5 minutes
- Codes can only be used once
- Email verification is optional (system works without it)
- For production, use proper email service (SendGrid, AWS SES, etc.)

---

## ⚠️ Important

- Email setup is **optional** - system works without it
- Verification codes are shown in WhatsApp if email not configured
- For production, use proper email service provider

