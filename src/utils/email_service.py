"""
Email Service for CROPSENSUS
Handles email verification and notifications
"""
import logging
import random
import string
from typing import Optional
from datetime import datetime, timedelta

# Optional email imports
try:
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    HAS_EMAIL = True
except ImportError:
    HAS_EMAIL = False

from config import settings

logger = logging.getLogger(__name__)


class EmailService:
    """Email service for sending verification codes and notifications"""
    
    def __init__(self):
        self.verification_codes = {}  # Store codes temporarily
        # Email configuration (should be in settings)
        self.smtp_server = getattr(settings, 'SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = getattr(settings, 'SMTP_PORT', 587)
        self.email_user = getattr(settings, 'EMAIL_USER', None)
        self.email_password = getattr(settings, 'EMAIL_PASSWORD', None)
        self.from_email = getattr(settings, 'FROM_EMAIL', 'noreply@cropsensus.com')
    
    def generate_verification_code(self, length: int = 6) -> str:
        """Generate random verification code"""
        return ''.join(random.choices(string.digits, k=length))
    
    def store_verification_code(self, email: str, title_deed: str, code: str):
        """Store verification code with expiration (5 minutes)"""
        self.verification_codes[email] = {
            'code': code,
            'title_deed': title_deed,
            'expires_at': datetime.now() + timedelta(minutes=5),
            'created_at': datetime.now()
        }
        logger.info(f"Verification code stored for {email}")
    
    def verify_code(self, email: str, code: str) -> tuple[bool, Optional[str]]:
        """Verify code and return (is_valid, title_deed)"""
        if email not in self.verification_codes:
            return False, None
        
        stored = self.verification_codes[email]
        
        # Check expiration
        if datetime.now() > stored['expires_at']:
            del self.verification_codes[email]
            return False, None
        
        # Check code
        if stored['code'] == code:
            title_deed = stored['title_deed']
            del self.verification_codes[email]  # Use once
            return True, title_deed
        
        return False, None
    
    def send_verification_email(self, email: str, name: str, title_deed: str, code: str) -> bool:
        """Send verification code email"""
        if not HAS_EMAIL:
            logger.warning("Email not configured. Code: " + code)
            return False
        
        if not self.email_user or not self.email_password:
            logger.warning("Email credentials not configured. Code: " + code)
            return False
        
        try:
            msg = MIMEMultipart()
            msg['From'] = self.from_email
            msg['To'] = email
            msg['Subject'] = "CROPSENSUS - Verify Your Registration"
            
            body = f"""
🌾 Welcome to CROPSENSUS!

Dear {name},

Thank you for registering your land with CROPSENSUS - The Intelligent Crop Awareness System for Africa.

Your verification code is: {code}

Title Deed: {title_deed}

This code will expire in 5 minutes.

Once verified, you will be able to:
✅ View satellite imagery of your land
✅ Get crop detection and health status
✅ Receive automatic updates via WhatsApp
✅ Access detailed farm zone information

If you did not register for CROPSENSUS, please ignore this email.

Best regards,
CROPSENSUS Team
"""
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email_user, self.email_password)
            server.send_message(msg)
            server.quit()
            
            logger.info(f"Verification email sent to {email}")
            return True
            
        except Exception as e:
            logger.error(f"Error sending email: {e}", exc_info=True)
            return False
    
    def send_welcome_email(self, email: str, name: str, title_deed: str, map_url: str) -> bool:
        """Send welcome email after verification"""
        if not HAS_EMAIL or not self.email_user or not self.email_password:
            logger.warning("Email not configured")
            return False
        
        try:
            msg = MIMEMultipart()
            msg['From'] = self.from_email
            msg['To'] = email
            msg['Subject'] = "CROPSENSUS - Registration Complete!"
            
            body = f"""
🌾 Welcome to CROPSENSUS!

Dear {name},

Your land has been successfully registered and verified!

Title Deed: {title_deed}

🎉 What's Next?

1. View Your Land Map: {map_url}
   - See satellite imagery of your field
   - View crop zones and health areas
   - Explore different farm zones

2. Use WhatsApp Bot:
   - Send *start to get started
   - Send *status {title_deed} to check your crops
   - Send *update {title_deed} to get latest analysis

3. Access Your Dashboard:
   - Visit: https://cropsensus.com/my-land/{title_deed}/view
   - View interactive maps
   - See crop detection results
   - Monitor health status

📱 WhatsApp Commands:
*start - Get started
*status {title_deed} - Check crop status
*update {title_deed} - Get latest update
*help - Show all commands

Thank you for using CROPSENSUS!

Best regards,
CROPSENSUS Team
"""
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email_user, self.email_password)
            server.send_message(msg)
            server.quit()
            
            logger.info(f"Welcome email sent to {email}")
            return True
            
        except Exception as e:
            logger.error(f"Error sending welcome email: {e}", exc_info=True)
            return False


# Global email service instance
email_service = EmailService()

