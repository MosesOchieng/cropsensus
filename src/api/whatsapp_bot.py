"""
WhatsApp Bot for CROPSENSUS
Simple WhatsApp interface for farmers using Twilio
"""
from fastapi import APIRouter, Request, Form, HTTPException, Depends
from fastapi.responses import PlainTextResponse
from sqlalchemy.orm import Session
from typing import Optional
from datetime import datetime
import logging
import re

# Optional Twilio imports
try:
    from twilio.twiml.messaging_response import MessagingResponse
    from twilio.request_validator import RequestValidator
    HAS_TWILIO = True
except ImportError:
    HAS_TWILIO = False
    # Create dummy classes if Twilio not installed
    class MessagingResponse:
        def __init__(self):
            self.messages = []
        def message(self, text):
            self.messages.append(text)
        def __str__(self):
            if self.messages:
                return f'<?xml version="1.0" encoding="UTF-8"?><Response><Message>{self.messages[0]}</Message></Response>'
            return '<?xml version="1.0" encoding="UTF-8"?><Response></Response>'

from ..models.database import get_db, Field, CropDetection, CropHealth
from ..models.land_registry import KenyaLandRegistry
from ..processing.satellite_processor import SatelliteProcessor
from ..models.crop_classifier import CropClassifier
from ..utils.vegetation_indices import VegetationIndices
from ..processing.weather_processor import WeatherProcessor
from config import settings

logger = logging.getLogger(__name__)

router = APIRouter()

# Initialize processors
satellite_processor = SatelliteProcessor()
crop_classifier = CropClassifier()
vegetation_indices = VegetationIndices()
weather_processor = WeatherProcessor()


class WhatsAppBot:
    """WhatsApp bot handler for farmer interactions"""
    
    def __init__(self):
        self.commands = {
            'start': self.handle_start,
            'register': self.handle_register,
            'verify': self.handle_verify,
            'status': self.handle_status,
            'update': self.handle_update,
            'map': self.handle_map,
            'help': self.handle_help,
            'menu': self.handle_menu,
        }
    
    def process_message(self, message_body: str, phone_number: str, db: Session) -> str:
        """Process incoming WhatsApp message and return response"""
        message_body = message_body.strip().lower()
        
        # Extract command
        if message_body.startswith('*'):
            # Command format: *register LR209/75/1234
            parts = message_body[1:].split(' ', 1)
            command = parts[0]
            args = parts[1] if len(parts) > 1 else ''
        elif message_body in self.commands:
            command = message_body
            args = ''
        elif message_body.startswith('/'):
            parts = message_body[1:].split(' ', 1)
            command = parts[0]
            args = parts[1] if len(parts) > 1 else ''
        else:
            # Default to help if no command recognized
            command = 'help'
            args = ''
        
        handler = self.commands.get(command, self.handle_help)
        try:
            return handler(args, phone_number, db)
        except Exception as e:
            logger.error(f"Error processing command {command}: {e}", exc_info=True)
            return f"❌ Sorry, there was an error processing your request. Please try again or type *help for assistance."
    
    def handle_start(self, args: str, phone_number: str, db: Session) -> str:
        """Welcome message - Bot Introduction"""
        return """🌾 *Welcome to CROPSENSUS!*

*The Intelligent Crop Awareness System for Africa*

👋 Hello! I'm *Cropsensus*, your AI-powered crop monitoring assistant.

*What I Can Do:*
🌾 Detect what crops are growing in your fields
🏥 Monitor crop health in real-time
🛰️ Use satellite imagery to analyze your farm
📍 Show you maps of your land with crop zones
💧 Track soil moisture and drought risk
⚡ Send alerts when crops need attention
📊 Provide detailed farm zone information

*How to Get Started:*
1️⃣ *Register your land* with your title deed number
2️⃣ *Verify your email* to receive a code
3️⃣ *Get started* monitoring your crops!

*Quick Commands:*
*register [TITLE_DEED] - Register your land
*verify [CODE] - Verify your email
*status [TITLE_DEED] - Check crop status
*update [TITLE_DEED] - Get latest update
*map [TITLE_DEED] - View your land map
*help - Show all commands

*Ready to start?* Type: *register LR209/75/1234
(Replace with your actual title deed number)

Let's help you grow better crops! 🌱📈"""
    
    def handle_help(self, args: str, phone_number: str, db: Session) -> str:
        """Show help"""
        return """📚 *CROPSENSUS WhatsApp Bot Help*

*Available Commands:*

*start
   Welcome message and introduction

*register [TITLE_DEED] [NAME] [EMAIL]
   Register your land
   Example: *register LR209/75/1234 John Kipchoge john@email.com

*verify [CODE] or *verify [EMAIL] [CODE]
   Verify your email
   Example: *verify 123456

*status [TITLE_DEED]
   Check your land status
   Example: *status LR209/75/1234

*update [TITLE_DEED]
   Get latest update on your crops
   Example: *update LR209/75/1234

*map [TITLE_DEED]
   View your land map with Sentinel imagery
   Example: *map LR209/75/1234

*menu
   Show main menu

*help
   Show this help message

*Need Support?*
Contact us at support@cropsensus.com"""
    
    def handle_menu(self, args: str, phone_number: str, db: Session) -> str:
        """Show main menu"""
        return """📋 *CROPSENSUS Main Menu*

1️⃣ Register Your Land
   *register [TITLE_DEED] [NAME] [EMAIL]

2️⃣ Verify Email
   *verify [CODE]

3️⃣ View Your Land Map
   *map [TITLE_DEED]
   (Shows Sentinel imagery & zones)

4️⃣ Check Crop Status
   *status [TITLE_DEED]

5️⃣ Get Latest Update
   *update [TITLE_DEED]
   (Full analysis with AI)

6️⃣ Help
   *help

*Choose a number or type a command!*"""
    
    def handle_register(self, args: str, phone_number: str, db: Session) -> str:
        """Register land by title deed - Enhanced with email verification"""
        if not args:
            return """📋 *Register Your Land*

Please provide your title deed number and details.

*Format:* 
*register LR209/75/1234

*Or with details:*
*register LR209/75/1234 John Kipchoge john@email.com

*Example:*
*register LR209/75/1234 John Kipchoge farmer@example.com

Your title deed number should start with LR or CR."""
        
        # Parse arguments
        parts = args.strip().upper().split()
        title_deed = parts[0] if parts else ""
        
        # Validate format
        if not KenyaLandRegistry.validate_title_deed_format(title_deed):
            return """❌ *Invalid Title Deed Format*

Kenya title deeds should:
• Start with LR or CR
• Have numbers separated by /
• Example: LR209/75/1234

Please try again with correct format."""
        
        # Lookup title deed
        land_data = KenyaLandRegistry.lookup_title_deed(title_deed)
        
        if not land_data:
            # Ask for additional details
            if len(parts) >= 3:
                farmer_name = " ".join(parts[1:-1])  # Everything except first (title deed) and last (email)
                email = parts[-1].lower()
            else:
                return f"""📝 *More Information Needed*

Title deed *{title_deed}* not found in our database.

*Please provide:*
1. Your name
2. Your email address

*Format:*
*register {title_deed} [YOUR NAME] [YOUR EMAIL]

*Example:*
*register {title_deed} John Kipchoge john@email.com"""
            
            # Get coordinates from user or use defaults
            latitude = -1.286389  # Default Nairobi coordinates
            longitude = 36.817223
            county = "Nairobi"
        else:
            # Get from lookup
            latitude = land_data["latitude"]
            longitude = land_data["longitude"]
            county = land_data.get("county", "Unknown")
            
            # Parse name and email if provided
            farmer_name = None
            email = None
            if len(parts) >= 3:
                farmer_name = " ".join(parts[1:-1])
                email = parts[-1].lower()
        
        # Check if already registered
        existing_field = db.query(Field).filter(
            Field.title_deed_number == title_deed
        ).first()
        
        if existing_field and existing_field.email_verified:
            return f"""✅ *Already Registered!*

Your land is already registered and verified:

*Title Deed:* {title_deed}
*County:* {existing_field.county or county}
*Location:* {latitude}, {longitude}

*Next Steps:*
• View map: *map {title_deed}
• Check status: *status {title_deed}
• Get update: *update {title_deed}"""
        
        # Generate verification code
        verification_code = email_service.generate_verification_code()
        
        # Create field ID
        title_deed_clean = title_deed.replace("/", "_").replace(".", "_")
        field_id = f"field_{title_deed_clean}_{latitude}_{longitude}".replace("-", "_")
        
        # Create or update field
        if existing_field:
            field = existing_field
            field.latitude = latitude
            field.longitude = longitude
            field.county = county
            field.area_hectares = land_data.get("area_hectares") if land_data else field.area_hectares
        else:
            field = Field(
                field_id=field_id,
                title_deed_number=title_deed,
                latitude=latitude,
                longitude=longitude,
                farmer_name=farmer_name or f"Farmer ({phone_number[-4:]})",
                farmer_email=email,
                farmer_phone=phone_number,
                county=county,
                area_hectares=land_data.get("area_hectares") if land_data else None,
                country="Kenya",
                parcel_number=land_data.get("parcel_number") if land_data else None,
                email_verified=False,
                verification_code=verification_code,
                registered_at=datetime.now()
            )
            db.add(field)
        
        # Update verification code
        field.verification_code = verification_code
        field.email_verified = False
        
        db.commit()
        
        # Send verification email if email provided
        if email:
            email_service.store_verification_code(email, title_deed, verification_code)
            email_sent = email_service.send_verification_email(
                email, 
                farmer_name or "Farmer",
                title_deed,
                verification_code
            )
            
            if email_sent:
                return f"""✅ *Registration Started!*

*Title Deed:* {title_deed}
*County:* {county}
*Location:* {latitude}, {longitude}

📧 *Verification Email Sent!*

A verification code has been sent to:
*{email}*

*Please check your email and verify:*
*verify [CODE]

*Example:*
*verify 123456

*Or if email didn't arrive, you can still use:*
*status {title_deed}
*update {title_deed}

*Note:* Verification gives you access to detailed maps and zone information."""
            else:
                return f"""⚠️ *Registration Started!*

*Title Deed:* {title_deed}
*County:* {county}
*Location:* {latitude}, {longitude}

📧 *Email Configuration Issue*

Your verification code is: *{verification_code}*

*Please verify with:*
*verify {verification_code}

*Note:* For full access to maps and zones, please verify your email."""
        else:
            return f"""✅ *Land Registered!*

*Title Deed:* {title_deed}
*County:* {county}
*Location:* {latitude}, {longitude}

*What's Next?*
• Check crop status: *status {title_deed}
• Get latest update: *update {title_deed}

*For email verification (optional):*
*verify [YOUR_EMAIL] [CODE]

Welcome to CROPSENSUS! 🌾"""
    
    def handle_verify(self, args: str, phone_number: str, db: Session) -> str:
        """Verify email with code"""
        if not args:
            return """📧 *Email Verification*

Please provide your verification code.

*Format:* *verify [CODE]

*Example:*
*verify 123456

*Or if you provided email during registration:*
*verify [YOUR_EMAIL] [CODE]

Check your email for the verification code."""
        
        parts = args.strip().split()
        
        if len(parts) == 1:
            # Just code provided - find field by phone number
            code = parts[0]
            phone_identifier = phone_number[-4:]
            field = db.query(Field).filter(
                Field.farmer_name.like(f"%{phone_identifier}%"),
                Field.verification_code == code
            ).first()
            
            if not field:
                return """❌ *Invalid Verification Code*

Please check your email for the correct code.

*Format:* *verify [CODE]

Or contact support if you didn't receive the email."""
        else:
            # Email and code provided
            email = parts[0].lower()
            code = parts[1]
            
            # Verify with email service
            is_valid, title_deed = email_service.verify_code(email, code)
            
            if not is_valid:
                return f"""❌ *Invalid or Expired Code*

The verification code is incorrect or has expired.

*Please try again:*
*verify {email} [CODE]

*Or request a new code during registration.*"""
            
            # Find field
            field = db.query(Field).filter(
                Field.title_deed_number == title_deed,
                Field.farmer_email == email
            ).first()
            
            if not field:
                return f"""❌ *Registration Not Found*

Could not find registration for {title_deed}.

*Please register first:*
*register {title_deed}"""
        
        # Verify field
        field.email_verified = True
        field.verified_at = datetime.now()
        field.verification_code = None
        db.commit()
        
        # Send welcome email with map link
        map_url = f"https://cropsensus.com/api/v1/farmer/my-land/{field.title_deed_number}/view"
        if field.farmer_email:
            email_service.send_welcome_email(
                field.farmer_email,
                field.farmer_name or "Farmer",
                field.title_deed_number,
                map_url
            )
        
        return f"""✅ *Email Verified Successfully!*

*Title Deed:* {field.title_deed_number}
*County:* {field.county or 'Unknown'}

🎉 *Congratulations!* Your registration is complete.

*Now You Can:*
🗺️ View your land map: *map {field.title_deed_number}
📊 Check crop status: *status {field.title_deed_number}
🔄 Get latest update: *update {field.title_deed_number}
📍 See farm zones and areas: *map {field.title_deed_number}

*Web Dashboard:*
Visit: {map_url}

*WhatsApp Commands:*
*map {field.title_deed_number} - View detailed map with Sentinel imagery
*status {field.title_deed_number} - Check crops and health
*update {field.title_deed_number} - Get latest analysis

Welcome to CROPSENSUS! 🌾📈"""
    
    def handle_map(self, args: str, phone_number: str, db: Session) -> str:
        """Show map information with Sentinel imagery and zones"""
        # Find title deed
        if args:
            title_deed = args.strip().upper()
        else:
            # Find user's registered field
            phone_identifier = phone_number[-4:]
            field = db.query(Field).filter(
                Field.farmer_name.like(f"%{phone_identifier}%")
            ).first()
            
            if not field:
                return """🗺️ *View Your Land Map*

Please provide your title deed number.

*Format:* *map LR209/75/1234

*Or register first:*
*register LR209/75/1234"""
            
            title_deed = field.title_deed_number
        
        # Get field
        field = db.query(Field).filter(
            Field.title_deed_number == title_deed
        ).first()
        
        if not field:
            return f"""❌ *Land Not Registered*

Title deed *{title_deed}* is not registered.

*Register now:*
*register {title_deed}"""
        
        # Get latest health data for zones
        latest_health = db.query(CropHealth).filter(
            CropHealth.field_id == field.field_id
        ).order_by(CropHealth.created_at.desc()).first()
        
        # Get latest detection
        latest_detection = db.query(CropDetection).filter(
            CropDetection.field_id == field.field_id
        ).order_by(CropDetection.created_at.desc()).first()
        
        # Build map message
        map_msg = f"""🗺️ *Your Land Map*

*Title Deed:* {title_deed}
*Location:* {field.latitude}, {field.longitude}
*County:* {field.county or 'Unknown'}
*Area:* {field.area_hectares or 'N/A'} hectares

🛰️ *Satellite Imagery:*
Sentinel-2 satellite imagery is available for your land.

*View Interactive Map:*
https://cropsensus.com/api/v1/farmer/my-land/{title_deed}/view

*Farm Zones & Areas:*"""
        
        if latest_health:
            healthy_pct = latest_health.healthy_percentage or 0
            moderate_pct = latest_health.moderate_percentage or 0
            stressed_pct = latest_health.stressed_percentage or 0
            
            map_msg += f"""

🟢 *Healthy Zone:* {healthy_pct:.1f}%
   - Optimal crop growth
   - Good vegetation coverage
   - NDVI: > 0.6

🟡 *Moderate Zone:* {moderate_pct:.1f}%
   - Adequate growth
   - May need attention
   - NDVI: 0.3-0.6

🔴 *Stressed Zone:* {stressed_pct:.1f}%
   - Needs immediate attention
   - Possible drought or disease
   - NDVI: < 0.3"""
        else:
            map_msg += """

*Run update to see zone information:*
*update {title_deed}"""
        
        if latest_detection:
            crop_type = latest_detection.crop_type.title()
            map_msg += f"""

🌾 *Crop Detected:*
*Type:* {crop_type}
*Confidence:* {latest_detection.confidence * 100:.0f}%"""
        
        map_msg += f"""

*Map Features:*
✅ Satellite imagery overlay
✅ Crop type zones
✅ Health status zones (green/yellow/red)
✅ Interactive markers
✅ Area measurements

*Get Detailed Analysis:*
*update {title_deed}

*View Full Map:*
https://cropsensus.com/api/v1/farmer/my-land/{title_deed}/view"""
        
        return map_msg
    
    def handle_status(self, args: str, phone_number: str, db: Session) -> str:
        """Check land status"""
        # Try to find title deed from args or user's registered fields
        if args:
            title_deed = args.strip().upper()
        else:
            # Find user's registered field by phone number (last 4 digits)
            phone_identifier = phone_number[-4:]
            field = db.query(Field).filter(
                Field.farmer_name.like(f"%{phone_identifier}%")
            ).first()
            
            if not field:
                return """📋 *Check Status*

Please provide your title deed number.

*Format:* *status LR209/75/1234

*Or register first:*
*register LR209/75/1234"""
            
            title_deed = field.title_deed_number
        
        # Get field
        field = db.query(Field).filter(
            Field.title_deed_number == title_deed
        ).first()
        
        if not field:
            return f"""❌ *Land Not Registered*

Title deed *{title_deed}* is not registered.

*Register now:*
*register {title_deed}"""
        
        # Get latest data
        latest_detection = db.query(CropDetection).filter(
            CropDetection.field_id == field.field_id
        ).order_by(CropDetection.created_at.desc()).first()
        
        latest_health = db.query(CropHealth).filter(
            CropHealth.field_id == field.field_id
        ).order_by(CropHealth.created_at.desc()).first()
        
        # Build status message
        status_msg = f"""📊 *Your Land Status*

*Title Deed:* {title_deed}
*County:* {field.county or 'Unknown'}
*Area:* {field.area_hectares or 'N/A'} hectares

"""
        
        if latest_detection:
            crop_type = latest_detection.crop_type.title()
            confidence = latest_detection.confidence * 100
            status_msg += f"""🌾 *Crop Detected:*
*Type:* {crop_type}
*Confidence:* {confidence:.0f}%
*Last Detection:* {latest_detection.created_at.strftime('%Y-%m-%d') if latest_detection.created_at else 'N/A'}

"""
        else:
            status_msg += """🌾 *Crop Detection:*
No detection yet. Run *update to analyze your crops.

"""
        
        if latest_health:
            health_status = latest_health.health_status.title()
            healthy_pct = latest_health.healthy_percentage or 0
            ndvi = latest_health.ndvi_mean or 0
            
            # Health emoji
            if health_status.lower() == 'healthy':
                health_emoji = '🟢'
            elif health_status.lower() == 'moderate':
                health_emoji = '🟡'
            else:
                health_emoji = '🔴'
            
            status_msg += f"""🏥 *Health Status:*
{health_emoji} *Status:* {health_status}
*Healthy Area:* {healthy_pct:.1f}%
*NDVI:* {ndvi:.2f}
*Last Assessment:* {latest_health.created_at.strftime('%Y-%m-%d') if latest_health.created_at else 'N/A'}

"""
        else:
            status_msg += """🏥 *Health Status:*
No health data yet. Run *update to assess your crops.

"""
        
        status_msg += """*Get Latest Update:*
*update {title_deed}"""
        
        return status_msg
    
    def handle_update(self, args: str, phone_number: str, db: Session) -> str:
        """Get latest update - Actually calls the APIs!"""
        # Find title deed
        if args:
            title_deed = args.strip().upper()
        else:
            # Find user's registered field
            phone_identifier = phone_number[-4:]
            field = db.query(Field).filter(
                Field.farmer_name.like(f"%{phone_identifier}%")
            ).first()
            
            if not field:
                return """📋 *Get Update*

Please provide your title deed number.

*Format:* *update LR209/75/1234

*Or register first:*
*register LR209/75/1234"""
            
            title_deed = field.title_deed_number
        
        # Get field
        field = db.query(Field).filter(
            Field.title_deed_number == title_deed
        ).first()
        
        if not field:
            return f"""❌ *Land Not Registered*

Title deed *{title_deed}* is not registered.

*Register now:*
*register {title_deed}"""
        
        try:
            # Actually call the APIs!
            logger.info(f"Processing update for {title_deed} from {phone_number}")
            
            # 1. Call crop detection API
            try:
                processed_data = satellite_processor.process_field(
                    field.latitude,
                    field.longitude,
                    int((field.area_hectares or 1) * 10000)  # Convert hectares to meters
                )
                
                if processed_data and "imagery" in processed_data:
                    imagery = processed_data["imagery"]
                    
                    # 2. Detect crop type
                    prediction = crop_classifier.predict(imagery, return_proba=True)
                    
                    # Store detection
                    detection = CropDetection(
                        field_id=field.field_id,
                        latitude=field.latitude,
                        longitude=field.longitude,
                        crop_type=prediction["crop_type"],
                        confidence=prediction["confidence"],
                        detection_method="ml_model",
                        imagery_source=imagery.get("source", "unknown"),
                        imagery_date=datetime.now(),
                        all_predictions=prediction.get("all_predictions", {}),
                    )
                    db.add(detection)
                    
                    # 3. Assess health
                    red = imagery.get("red")
                    nir = imagery.get("nir")
                    blue = imagery.get("blue")
                    
                    if red is not None and nir is not None:
                        # Calculate NDVI
                        ndvi = vegetation_indices.calculate_ndvi(red, nir)
                        health_map, ndvi_stats = vegetation_indices.assess_health(
                            ndvi,
                            healthy_threshold=0.6,
                            stressed_threshold=0.3
                        )
                        
                        # Calculate EVI if blue available
                        evi_stats = None
                        if blue is not None:
                            evi = vegetation_indices.calculate_evi(red, nir, blue)
                            evi_stats = {
                                "mean": float(np.mean(evi)),
                                "std": float(np.std(evi)),
                                "min": float(np.min(evi)),
                                "max": float(np.max(evi))
                            }
                        
                        # Get weather data
                        weather_data = weather_processor.get_weather_data(
                            field.latitude, field.longitude
                        )
                        
                        # Estimate soil moisture
                        soil_moisture = weather_processor.estimate_soil_moisture(
                            ndvi_stats["mean"],
                            weather_data.get("precipitation", 0) if weather_data else 0
                        )
                        
                        # Assess drought risk
                        drought_risk = weather_processor.assess_drought_risk(
                            ndvi_stats["mean"],
                            weather_data or {}
                        )
                        
                        # Determine health status
                        healthy_pct = ndvi_stats.get("healthy_percentage", 0)
                        stressed_pct = ndvi_stats.get("stressed_percentage", 0)
                        
                        if healthy_pct > 60:
                            health_status = "healthy"
                        elif stressed_pct > 40:
                            health_status = "stressed"
                        else:
                            health_status = "moderate"
                        
                        # Store health assessment
                        health = CropHealth(
                            field_id=field.field_id,
                            latitude=field.latitude,
                            longitude=field.longitude,
                            ndvi_mean=float(ndvi_stats["mean"]),
                            ndvi_std=float(ndvi_stats["std"]),
                            ndvi_min=float(ndvi_stats["min"]),
                            ndvi_max=float(ndvi_stats["max"]),
                            evi_mean=evi_stats["mean"] if evi_stats else None,
                            health_status=health_status,
                            healthy_percentage=healthy_pct,
                            moderate_percentage=ndvi_stats.get("moderate_percentage", 0),
                            stressed_percentage=stressed_pct,
                            soil_moisture=soil_moisture,
                            drought_risk=drought_risk,
                            assessment_method="ndvi_analysis"
                        )
                        db.add(health)
                        
                        # Generate alerts if needed
                        if health_status == "stressed" or drought_risk.get("risk_level") == "high":
                            alert = Alert(
                                field_id=field.field_id,
                                alert_type="drought" if drought_risk.get("risk_level") == "high" else "stress",
                                severity="high" if health_status == "stressed" else "moderate",
                                message=f"Crop stress detected. NDVI: {ndvi_stats['mean']:.2f}. {drought_risk.get('message', '')}",
                                crop_type=prediction["crop_type"],
                                location={"latitude": field.latitude, "longitude": field.longitude},
                                alert_metadata={"ndvi": ndvi_stats["mean"], "drought_risk": drought_risk}
                            )
                            db.add(alert)
                    
                    db.commit()
                    
                    # Build success message
                    crop_type = prediction["crop_type"].title()
                    confidence = prediction["confidence"] * 100
                    
                    if red is not None and nir is not None:
                        health_emoji = '🟢' if health_status == 'healthy' else ('🟡' if health_status == 'moderate' else '🔴')
                        
                        return f"""✅ *Update Complete!*

*Title Deed:* {title_deed}

🌾 *Crop Detected:*
*Type:* {crop_type}
*Confidence:* {confidence:.0f}%

🏥 *Health Status:*
{health_emoji} *Status:* {health_status.title()}
*Healthy Area:* {healthy_pct:.1f}%
*NDVI:* {ndvi_stats['mean']:.2f}

💧 *Soil Moisture:* {soil_moisture:.1%}
⚠️ *Drought Risk:* {drought_risk.get('risk_level', 'unknown').title()}

*Check full details:*
*status {title_deed}"""
                    else:
                        return f"""✅ *Update Complete!*

*Title Deed:* {title_deed}

🌾 *Crop Detected:*
*Type:* {crop_type}
*Confidence:* {confidence:.0f}%

⚠️ Health assessment incomplete - insufficient imagery data.

*Check status:*
*status {title_deed}"""
                
                else:
                    return f"""⚠️ *Update Started*

Could not fetch satellite imagery at this time.

*Please try again later.*

*Check existing status:*
*status {title_deed}"""
                    
            except Exception as e:
                logger.error(f"Error processing update: {e}", exc_info=True)
                db.rollback()
                return f"""⚠️ *Update Error*

There was an error processing your update.

*Error:* {str(e)[:50]}...

*Please try again later or check:*
*status {title_deed}"""
        
        except Exception as e:
            logger.error(f"Error in handle_update: {e}", exc_info=True)
            return f"""❌ *Error*

An error occurred: {str(e)[:50]}...

*Please try again later.*"""


# Global bot instance
bot = WhatsAppBot()


@router.post("/whatsapp", response_class=PlainTextResponse)
async def whatsapp_webhook(
    request: Request,
    From: str = Form(...),
    Body: str = Form(...),
    db: Session = Depends(get_db)
):
    """
    WhatsApp webhook endpoint for Twilio
    
    Handles incoming WhatsApp messages and processes commands
    """
    try:
        # Validate Twilio request (optional but recommended)
        # In production, validate using Twilio's RequestValidator
        
        # Extract phone number and message
        phone_number = From.replace("whatsapp:", "")
        message_body = Body
        
        logger.info(f"WhatsApp message from {phone_number}: {message_body}")
        
        # Process message
        response_text = bot.process_message(message_body, phone_number, db)
        
        # Create TwiML response
        if not HAS_TWILIO:
            logger.warning("Twilio not installed. Install with: pip install twilio")
            # Return simple XML response for testing
            return f'<?xml version="1.0" encoding="UTF-8"?><Response><Message>{response_text}</Message></Response>'
        
        response = MessagingResponse()
        response.message(response_text)
        
        return str(response)
    
    except Exception as e:
        logger.error(f"Error processing WhatsApp message: {e}", exc_info=True)
        error_msg = "❌ Sorry, there was an error. Please try again later or contact support."
        if not HAS_TWILIO:
            return f'<?xml version="1.0" encoding="UTF-8"?><Response><Message>{error_msg}</Message></Response>'
        response = MessagingResponse()
        response.message(error_msg)
        return str(response)


@router.get("/whatsapp/test", response_class=PlainTextResponse)
async def whatsapp_test():
    """Test endpoint for WhatsApp bot"""
    return """✅ WhatsApp Bot is Running!

This is a test endpoint. The actual WhatsApp webhook is at:
POST /api/v1/whatsapp

Configure your Twilio WhatsApp number to point to:
https://your-domain.com/api/v1/whatsapp

Commands available:
*start - Welcome message
*register [TITLE_DEED] - Register land
*status [TITLE_DEED] - Check status
*update [TITLE_DEED] - Get update
*help - Show help
*menu - Show menu"""

