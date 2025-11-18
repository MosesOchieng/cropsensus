"""
FastAPI Routes for CROPSENSUS
"""
from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime
import logging
import numpy as np

from .schemas import (
    FieldLocationRequest, CropDetectionRequest, CropDetectionResponse,
    HealthAssessmentRequest, HealthAssessmentResponse,
    GroundTruthRequest, CropMapRequest, CropMapResponse,
    AlertResponse, MessageResponse
)
from ..models.database import get_db, Field, CropDetection, CropHealth, GroundTruth, CropMap, Alert
from ..processing.satellite_processor import SatelliteProcessor
from ..models.crop_classifier import CropClassifier
from ..utils.vegetation_indices import VegetationIndices
from ..processing.weather_processor import WeatherProcessor
from ..utils.gps_handler import GPSHandler
from config import settings

logger = logging.getLogger(__name__)

router = APIRouter()

# Import and include farmer routes for Kenya title deed support
try:
    from .farmer_routes import router as farmer_router
    router.include_router(farmer_router, prefix="/farmer", tags=["farmer"])
except ImportError as e:
    logger.warning(f"Could not import farmer routes: {e}")

# Import and include WhatsApp bot routes
try:
    from .whatsapp_bot import router as whatsapp_router
    router.include_router(whatsapp_router, tags=["whatsapp"])
except ImportError as e:
    logger.warning(f"Could not import WhatsApp bot routes: {e}")

# Initialize processors
satellite_processor = SatelliteProcessor()
crop_classifier = CropClassifier()
vegetation_indices = VegetationIndices()
weather_processor = WeatherProcessor()


@router.get("/", response_model=MessageResponse)
async def root():
    """Root endpoint"""
    return {
        "message": "🌾 CROPSENSUS API - The Intelligent Crop Awareness System for Africa",
        "status": "success"
    }


@router.get("/health", response_model=MessageResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "message": "CROPSENSUS API is running",
        "status": "success"
    }


@router.post("/detect", response_model=CropDetectionResponse)
async def detect_crop(request: CropDetectionRequest, db: Session = Depends(get_db)):
    """
    Detect crop type in a field using satellite imagery and ML
    
    This endpoint uses satellite imagery and AI/ML models to automatically
    identify what crop is growing in a field.
    """
    try:
        # Validate GPS coordinates
        if not GPSHandler.validate_coordinates(request.latitude, request.longitude):
            raise HTTPException(status_code=400, detail="Invalid GPS coordinates")
        
        # Get satellite imagery
        processed_data = satellite_processor.process_field(
            request.latitude,
            request.longitude,
            request.field_size_meters or 1000
        )
        
        if not processed_data or "imagery" not in processed_data:
            raise HTTPException(
                status_code=404,
                detail="Could not retrieve satellite imagery for this location"
            )
        
        imagery = processed_data["imagery"]
        
        # Classify crop
        prediction = crop_classifier.predict(imagery, return_proba=True)
        
        # Store detection in database
        detection = CropDetection(
            latitude=request.latitude,
            longitude=request.longitude,
            crop_type=prediction["crop_type"],
            confidence=prediction["confidence"],
            detection_method="ml_model",
            imagery_source=imagery.get("source", "unknown"),
            imagery_date=datetime.fromisoformat(imagery.get("acquisition_date", datetime.now().isoformat())),
            all_predictions=prediction.get("all_predictions", {}),
            field_id=f"field_{request.latitude}_{request.longitude}"
        )
        db.add(detection)
        db.commit()
        
        return CropDetectionResponse(
            field_id=detection.field_id,
            location={
                "latitude": request.latitude,
                "longitude": request.longitude
            },
            crop_type=prediction["crop_type"],
            confidence=prediction["confidence"],
            all_predictions=prediction.get("all_predictions", {}),
            imagery_source=imagery.get("source", "unknown"),
            imagery_date=imagery.get("acquisition_date"),
            processed_at=datetime.now().isoformat()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error detecting crop: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error detecting crop: {str(e)}")


@router.post("/health", response_model=HealthAssessmentResponse)
async def assess_health(request: HealthAssessmentRequest, db: Session = Depends(get_db)):
    """
    Assess crop health using NDVI, EVI, and weather data
    
    Provides real-time crop health monitoring including:
    - NDVI/EVI statistics
    - Health status (healthy, moderate, stressed)
    - Soil moisture estimation
    - Drought risk assessment
    """
    try:
        # Validate GPS coordinates
        if not GPSHandler.validate_coordinates(request.latitude, request.longitude):
            raise HTTPException(status_code=400, detail="Invalid GPS coordinates")
        
        # Get satellite imagery
        processed_data = satellite_processor.process_field(
            request.latitude,
            request.longitude,
            request.field_size_meters or 1000
        )
        
        if not processed_data or "imagery" not in processed_data:
            raise HTTPException(
                status_code=404,
                detail="Could not retrieve satellite imagery for this location"
            )
        
        imagery = processed_data["imagery"]
        
        # Calculate vegetation indices
        red = imagery.get("red")
        nir = imagery.get("nir")
        blue = imagery.get("blue")
        
        if red is None or nir is None:
            raise HTTPException(status_code=400, detail="Insufficient imagery data")
        
        # Calculate NDVI
        ndvi = vegetation_indices.calculate_ndvi(red, nir)
        health_map, ndvi_stats = vegetation_indices.assess_health(
            ndvi,
            healthy_threshold=settings.NDVI_THRESHOLD_HEALTHY,
            stressed_threshold=settings.NDVI_THRESHOLD_STRESSED
        )
        
        # Calculate EVI if blue band available
        evi = None
        evi_stats = None
        if blue is not None:
            evi = vegetation_indices.calculate_evi(red, nir, blue)
            evi_valid = evi[~np.isnan(evi)]
            if len(evi_valid) > 0:
                evi_stats = {
                    "mean": float(np.mean(evi_valid)),
                    "median": float(np.median(evi_valid)),
                    "std": float(np.std(evi_valid)),
                    "min": float(np.min(evi_valid)),
                    "max": float(np.max(evi_valid))
                }
        
        # Get weather data and soil moisture
        weather_summary = await weather_processor.get_field_weather_summary(
            request.latitude,
            request.longitude
        )
        
        soil_moisture = weather_summary.get("soil_moisture", 0.5)
        drought_assessment = weather_summary.get("drought_assessment", {})
        
        # Determine overall health status
        if ndvi_stats["healthy_percentage"] >= 60:
            health_status = "healthy"
        elif ndvi_stats["stressed_percentage"] >= 50:
            health_status = "stressed"
        else:
            health_status = "moderate"
        
        # Store health data
        health_record = CropHealth(
            latitude=request.latitude,
            longitude=request.longitude,
            field_id=f"field_{request.latitude}_{request.longitude}",
            ndvi_mean=ndvi_stats["mean_ndvi"],
            ndvi_median=ndvi_stats["median_ndvi"],
            evi_mean=evi_stats["mean"] if evi_stats else None,
            health_status=health_status,
            healthy_percentage=ndvi_stats["healthy_percentage"],
            moderate_percentage=ndvi_stats["moderate_percentage"],
            stressed_percentage=ndvi_stats["stressed_percentage"],
            soil_moisture=soil_moisture,
            drought_risk=drought_assessment.get("risk_level", "unknown"),
            weather_data=weather_summary.get("weather"),
            imagery_date=datetime.fromisoformat(imagery.get("acquisition_date", datetime.now().isoformat()))
        )
        db.add(health_record)
        db.commit()
        
        return HealthAssessmentResponse(
            location={
                "latitude": request.latitude,
                "longitude": request.longitude
            },
            ndvi_statistics=ndvi_stats,
            evi_statistics=evi_stats,
            health_status=health_status,
            healthy_percentage=ndvi_stats["healthy_percentage"],
            moderate_percentage=ndvi_stats["moderate_percentage"],
            stressed_percentage=ndvi_stats["stressed_percentage"],
            soil_moisture=soil_moisture,
            drought_risk=drought_assessment,
            weather_summary=weather_summary.get("weather"),
            processed_at=datetime.now().isoformat()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error assessing health: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error assessing health: {str(e)}")


@router.post("/ground-truth", response_model=MessageResponse)
async def submit_ground_truth(request: GroundTruthRequest, db: Session = Depends(get_db)):
    """
    Submit ground truth data from field scouts
    
    This improves model accuracy by providing validated field data.
    """
    try:
        # Check if field exists
        field = db.query(Field).filter(Field.field_id == request.field_id).first()
        if not field:
            raise HTTPException(status_code=404, detail="Field not found")
        
        # Create or update ground truth
        ground_truth = db.query(GroundTruth).filter(
            GroundTruth.field_id == request.field_id
        ).first()
        
        if ground_truth:
            # Update existing
            ground_truth.crop_type = request.crop_type
            ground_truth.planting_date = request.planting_date
            ground_truth.expected_harvest_date = request.expected_harvest_date
            ground_truth.crop_variety = request.crop_variety
            ground_truth.confidence = request.confidence
            ground_truth.scout_id = request.scout_id
            ground_truth.notes = request.notes
        else:
            # Create new
            ground_truth = GroundTruth(
                field_id=request.field_id,
                crop_type=request.crop_type,
                planting_date=request.planting_date,
                expected_harvest_date=request.expected_harvest_date,
                crop_variety=request.crop_variety,
                confidence=request.confidence,
                scout_id=request.scout_id,
                notes=request.notes
            )
            db.add(ground_truth)
        
        db.commit()
        
        return {
            "message": "Ground truth data submitted successfully",
            "status": "success"
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error submitting ground truth: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error submitting ground truth: {str(e)}")


@router.post("/map", response_model=CropMapResponse)
async def generate_crop_map(request: CropMapRequest, db: Session = Depends(get_db)):
    """
    Generate crop map for a region
    
    Creates an automated crop map showing what crops are growing
    across a specified area (county, national, or custom region).
    """
    try:
        # Query all detections in the bounding box
        detections = db.query(CropDetection).filter(
            CropDetection.latitude >= request.min_latitude,
            CropDetection.latitude <= request.max_latitude,
            CropDetection.longitude >= request.min_longitude,
            CropDetection.longitude <= request.max_longitude
        ).all()
        
        if not detections:
            raise HTTPException(
                status_code=404,
                detail="No crop detection data found for this region"
            )
        
        # Calculate crop distribution
        crop_counts = {}
        total_area = 0.0
        
        for detection in detections:
            crop_type = detection.crop_type
            if crop_type not in crop_counts:
                crop_counts[crop_type] = {"count": 0, "area": 0.0}
            crop_counts[crop_type]["count"] += 1
        
        # Store crop map
        crop_map = CropMap(
            region_name=request.region_name or "Custom Region",
            region_type=request.region_type or "custom",
            bounding_box={
                "min_latitude": request.min_latitude,
                "max_latitude": request.max_latitude,
                "min_longitude": request.min_longitude,
                "max_longitude": request.max_longitude
            },
            crop_distribution=crop_counts,
            total_area_hectares=total_area if total_area > 0 else None,
            imagery_date=datetime.now()
        )
        db.add(crop_map)
        db.commit()
        
        return CropMapResponse(
            region_name=crop_map.region_name,
            region_type=crop_map.region_type,
            bounding_box=crop_map.bounding_box,
            crop_distribution=crop_counts,
            total_fields=len(detections),
            total_area_hectares=crop_map.total_area_hectares,
            generated_at=datetime.now().isoformat()
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating crop map: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error generating crop map: {str(e)}")


@router.get("/alerts", response_model=List[AlertResponse])
async def get_alerts(
    field_id: Optional[str] = None,
    alert_type: Optional[str] = None,
    resolved: Optional[bool] = None,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get system alerts (drought, stress, harvest time, etc.)
    """
    query = db.query(Alert)
    
    if field_id:
        query = query.filter(Alert.field_id == field_id)
    if alert_type:
        query = query.filter(Alert.alert_type == alert_type)
    if resolved is not None:
        query = query.filter(Alert.resolved == resolved)
    
    alerts = query.order_by(Alert.created_at.desc()).limit(limit).all()
    
    return [
        AlertResponse(
            id=alert.id,
            field_id=alert.field_id,
            alert_type=alert.alert_type,
            severity=alert.severity,
            message=alert.message,
            crop_type=alert.crop_type,
            location=alert.location,
            resolved=alert.resolved,
            created_at=alert.created_at.isoformat()
        )
        for alert in alerts
    ]


@router.post("/fields", response_model=MessageResponse)
async def create_field(request: FieldLocationRequest, db: Session = Depends(get_db)):
    """
    Register a new field location
    """
    try:
        if not GPSHandler.validate_coordinates(request.latitude, request.longitude):
            raise HTTPException(status_code=400, detail="Invalid GPS coordinates")
        
        field_id = request.field_id or f"field_{request.latitude}_{request.longitude}"
        
        # Check if field exists
        existing = db.query(Field).filter(Field.field_id == field_id).first()
        if existing:
            raise HTTPException(status_code=400, detail="Field with this ID already exists")
        
        field = Field(
            field_id=field_id,
            latitude=request.latitude,
            longitude=request.longitude,
            area_hectares=request.area_hectares,
            farmer_name=request.farmer_name,
            village=request.village,
            county=request.county,
            country=request.country
        )
        db.add(field)
        db.commit()
        
        return {
            "message": f"Field {field_id} registered successfully",
            "status": "success"
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error creating field: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error creating field: {str(e)}")

