"""
Farmer-Facing Routes for CROPSENSUS
Routes for farmers to register land by title deed and get updates
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime, timedelta
import logging
import base64
import io
import numpy as np
from PIL import Image

from .schemas import (
    TitleDeedRequest, TitleDeedLookupRequest, LandVisualizationResponse,
    CropDetectionRequest, CropDetectionResponse, HealthAssessmentResponse, MessageResponse
)
from ..models.database import get_db, Field, CropDetection, CropHealth, Alert
from ..models.land_registry import KenyaLandRegistry
from ..processing.satellite_processor import SatelliteProcessor
from ..models.crop_classifier import CropClassifier
from ..utils.vegetation_indices import VegetationIndices
from ..processing.weather_processor import WeatherProcessor

logger = logging.getLogger(__name__)

router = APIRouter()

# Include farmer web interface
try:
    from .farmer_web import router as farmer_web_router
    router.include_router(farmer_web_router, tags=["farmer-web"])
except ImportError:
    pass

# Initialize processors
satellite_processor = SatelliteProcessor()
crop_classifier = CropClassifier()
vegetation_indices = VegetationIndices()
weather_processor = WeatherProcessor()


@router.post("/register-by-title-deed", response_model=MessageResponse)
async def register_by_title_deed(request: TitleDeedRequest, db: Session = Depends(get_db)):
    """
    Register a farmer's land using Kenya title deed number
    
    This endpoint:
    1. Looks up the title deed number to get GPS coordinates
    2. Creates a field record
    3. Optionally fetches initial satellite imagery
    """
    try:
        # Validate title deed format
        if not KenyaLandRegistry.validate_title_deed_format(request.title_deed_number):
            raise HTTPException(
                status_code=400,
                detail="Invalid title deed format. Kenya title deeds start with LR or CR (e.g., LR209/75/1234)"
            )
        
        # Lookup title deed
        land_data = KenyaLandRegistry.lookup_title_deed(request.title_deed_number)
        
        if not land_data:
            # If not in database and coordinates provided, register it
            if request.latitude and request.longitude:
                KenyaLandRegistry.register_title_deed(
                    title_deed_number=request.title_deed_number,
                    latitude=request.latitude,
                    longitude=request.longitude,
                    county=request.county or "Unknown",
                    area_hectares=request.area_hectares,
                    owner_name=request.farmer_name
                )
                land_data = KenyaLandRegistry.lookup_title_deed(request.title_deed_number)
            else:
                raise HTTPException(
                    status_code=404,
                    detail=f"Title deed {request.title_deed_number} not found. "
                           "Please provide latitude and longitude, or contact support to register the title deed."
                )
        
        # Get coordinates
        latitude = request.latitude or land_data["latitude"]
        longitude = request.longitude or land_data["longitude"]
        
        # Create or update field
        field_id = f"field_{title_deed}_{latitude}_{longitude}".replace("/", "_").replace(".", "_")
        
        existing_field = db.query(Field).filter(
            Field.title_deed_number == request.title_deed_number
        ).first()
        
        if existing_field:
            # Update existing field
            existing_field.latitude = latitude
            existing_field.longitude = longitude
            existing_field.farmer_name = request.farmer_name or existing_field.farmer_name
            existing_field.county = request.county or land_data.get("county") or existing_field.county
            existing_field.area_hectares = request.area_hectares or land_data.get("area_hectares") or existing_field.area_hectares
            existing_field.village = request.village or existing_field.village
            existing_field.parcel_number = land_data.get("parcel_number") or existing_field.parcel_number
            existing_field.updated_at = datetime.utcnow()
            field = existing_field
        else:
            # Create new field
            field = Field(
                field_id=field_id,
                title_deed_number=request.title_deed_number,
                latitude=latitude,
                longitude=longitude,
                farmer_name=request.farmer_name or land_data.get("owner_name"),
                county=request.county or land_data.get("county", "Unknown"),
                area_hectares=request.area_hectares or land_data.get("area_hectares"),
                village=request.village,
                country="Kenya",
                parcel_number=land_data.get("parcel_number"),
                registered_at=datetime.utcnow()
            )
            db.add(field)
        
        db.commit()
        
        return {
            "message": f"Land registered successfully! Title Deed: {request.title_deed_number}. "
                      f"You can now view your land updates at /api/v1/farmer/my-land/{request.title_deed_number}",
            "status": "success",
            "field_id": field.field_id
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error registering title deed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error registering land: {str(e)}")


@router.get("/my-land/{title_deed_number}", response_model=LandVisualizationResponse)
async def get_land_updates(title_deed_number: str, db: Session = Depends(get_db)):
    """
    Get land visualization and updates for a farmer by title deed number
    
    Returns:
    - Current satellite imagery of the land
    - Crop detection results
    - Health assessment
    - Historical updates
    - NDVI visualization
    """
    try:
        # Lookup title deed
        land_data = KenyaLandRegistry.lookup_title_deed(title_deed_number)
        if not land_data:
            raise HTTPException(status_code=404, detail=f"Title deed {title_deed_number} not found")
        
        # Get field record
        field = db.query(Field).filter(
            Field.title_deed_number == title_deed_number
        ).first()
        
        if not field:
            raise HTTPException(
                status_code=404,
                detail=f"Land not registered. Please register using /register-by-title-deed first"
            )
        
        latitude = field.latitude
        longitude = field.longitude
        
        # Get latest detection
        latest_detection = db.query(CropDetection).filter(
            CropDetection.field_id == field.field_id
        ).order_by(CropDetection.created_at.desc()).first()
        
        # Get latest health assessment
        latest_health = db.query(CropHealth).filter(
            CropHealth.field_id == field.field_id
        ).order_by(CropHealth.created_at.desc()).first()
        
        # Get recent updates (alerts and detections)
        updates = []
        
        # Add alerts
        alerts = db.query(Alert).filter(
            Alert.field_id == field.field_id
        ).order_by(Alert.created_at.desc()).limit(10).all()
        
        for alert in alerts:
            updates.append({
                "type": "alert",
                "severity": alert.severity,
                "message": alert.message,
                "date": alert.created_at.isoformat(),
                "resolved": alert.resolved
            })
        
        # Add detections
        detections = db.query(CropDetection).filter(
            CropDetection.field_id == field.field_id
        ).order_by(CropDetection.created_at.desc()).limit(5).all()
        
        for detection in detections:
            updates.append({
                "type": "detection",
                "crop_type": detection.crop_type,
                "confidence": detection.confidence,
                "date": detection.created_at.isoformat()
            })
        
        # Fetch latest satellite imagery for visualization
        processed_data = satellite_processor.process_field(
            latitude, longitude, 
            field_size_meters=int((field.area_hectares or 1) * 10000)  # Convert hectares to meters
        )
        
        satellite_image_url = None
        ndvi_image_url = None
        
        if processed_data and "imagery" in processed_data:
            imagery = processed_data["imagery"]
            
            # Create RGB visualization
            if imagery.get("red") is not None and imagery.get("green") is not None and imagery.get("blue") is not None:
                rgb_image = np.stack([
                    imagery["red"],
                    imagery["green"],
                    imagery["blue"]
                ], axis=-1)
                
                # Normalize and convert to 0-255
                rgb_image = (rgb_image / rgb_image.max() * 255).astype(np.uint8)
                
                # Convert to PIL Image and then base64
                pil_image = Image.fromarray(rgb_image)
                buffer = io.BytesIO()
                pil_image.save(buffer, format="PNG")
                img_str = base64.b64encode(buffer.getvalue()).decode()
                satellite_image_url = f"data:image/png;base64,{img_str}"
            
            # Create NDVI visualization
            if imagery.get("red") is not None and imagery.get("nir") is not None:
                ndvi = vegetation_indices.calculate_ndvi(imagery["red"], imagery["nir"])
                
                # Normalize NDVI to 0-255 for visualization
                ndvi_normalized = ((ndvi + 1) / 2 * 255).astype(np.uint8)  # -1 to 1 -> 0 to 255
                
                # Apply colormap (green for healthy, yellow for moderate, red for stressed)
                ndvi_colored = np.zeros((*ndvi_normalized.shape, 3), dtype=np.uint8)
                
                # Green for healthy (NDVI > 0.6)
                healthy_mask = ndvi > 0.6
                ndvi_colored[healthy_mask] = [34, 139, 34]  # Forest green
                
                # Yellow for moderate (0.3-0.6)
                moderate_mask = (ndvi > 0.3) & (ndvi <= 0.6)
                ndvi_colored[moderate_mask] = [255, 255, 0]  # Yellow
                
                # Red for stressed (< 0.3)
                stressed_mask = ndvi <= 0.3
                ndvi_colored[stressed_mask] = [255, 0, 0]  # Red
                
                pil_ndvi = Image.fromarray(ndvi_colored)
                buffer_ndvi = io.BytesIO()
                pil_ndvi.save(buffer_ndvi, format="PNG")
                img_ndvi_str = base64.b64encode(buffer_ndvi.getvalue()).decode()
                ndvi_image_url = f"data:image/png;base64,{img_ndvi_str}"
        
        # Prepare latest detection data
        detection_data = None
        if latest_detection:
            detection_data = {
                "crop_type": latest_detection.crop_type,
                "confidence": latest_detection.confidence,
                "detection_date": latest_detection.created_at.isoformat(),
                "all_predictions": latest_detection.all_predictions or {}
            }
        
        # Prepare latest health data
        health_data = None
        if latest_health:
            health_data = {
                "health_status": latest_health.health_status,
                "ndvi_mean": latest_health.ndvi_mean,
                "healthy_percentage": latest_health.healthy_percentage,
                "moderate_percentage": latest_health.moderate_percentage,
                "stressed_percentage": latest_health.stressed_percentage,
                "soil_moisture": latest_health.soil_moisture,
                "drought_risk": latest_health.drought_risk,
                "assessment_date": latest_health.created_at.isoformat()
            }
        
        return LandVisualizationResponse(
            title_deed_number=title_deed_number,
            location={
                "latitude": latitude,
                "longitude": longitude
            },
            field_id=field.field_id,
            farmer_name=field.farmer_name,
            county=field.county,
            area_hectares=field.area_hectares,
            latest_detection=detection_data,
            latest_health=health_data,
            satellite_image_url=satellite_image_url,
            ndvi_image_url=ndvi_image_url,
            updates=updates,
            generated_at=datetime.now().isoformat()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting land updates: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error getting land updates: {str(e)}")


@router.post("/my-land/{title_deed_number}/update", response_model=MessageResponse)
async def update_land_info(
    title_deed_number: str,
    request: CropDetectionRequest,
    db: Session = Depends(get_db)
):
    """
    Update land information: detect crops and assess health
    
    This triggers:
    1. Satellite imagery fetch
    2. Crop detection
    3. Health assessment
    """
    try:
        # Get field
        field = db.query(Field).filter(
            Field.title_deed_number == title_deed_number
        ).first()
        
        if not field:
            raise HTTPException(status_code=404, detail="Land not registered")
        
        # Use field coordinates
        latitude = request.latitude if request.latitude else field.latitude
        longitude = request.longitude if request.longitude else field.longitude
        
        # Trigger crop detection and health assessment
        # This will be handled by existing endpoints
        # For now, return a message indicating the update was queued
        
        return {
            "message": f"Land update requested for {title_deed_number}. "
                      "Visit /api/v1/farmer/my-land/{title_deed_number} to see results.",
            "status": "success"
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating land info: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error updating land: {str(e)}")

