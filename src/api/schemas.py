"""
Pydantic schemas for API requests and responses
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any
from datetime import datetime


class FieldLocationRequest(BaseModel):
    """Request schema for field location"""
    latitude: float = Field(..., ge=-90, le=90, description="Latitude (-90 to 90)")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude (-180 to 180)")
    field_id: Optional[str] = None
    area_hectares: Optional[float] = None
    farmer_name: Optional[str] = None
    village: Optional[str] = None
    county: Optional[str] = None
    country: Optional[str] = None


class TitleDeedRequest(BaseModel):
    """Request schema for Kenya title deed registration"""
    title_deed_number: str = Field(..., description="Kenya title deed number (e.g., LR209/75/1234)")
    farmer_name: Optional[str] = None
    phone_number: Optional[str] = None
    email: Optional[str] = None
    county: Optional[str] = None
    village: Optional[str] = None
    area_hectares: Optional[float] = None
    # If coordinates not known, system will lookup from title deed
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class TitleDeedLookupRequest(BaseModel):
    """Request schema for title deed lookup"""
    title_deed_number: str = Field(..., description="Kenya title deed number")


class CropDetectionRequest(BaseModel):
    """Request schema for crop detection"""
    latitude: float
    longitude: float
    field_size_meters: Optional[float] = Field(default=1000, description="Field size in meters")
    return_imagery: Optional[bool] = Field(default=False, description="Return processed imagery data")
    title_deed_number: Optional[str] = Field(None, description="Optional: Kenya title deed number")


class CropDetectionResponse(BaseModel):
    """Response schema for crop detection"""
    field_id: Optional[str]
    title_deed_number: Optional[str]
    location: Dict[str, float]
    crop_type: str
    confidence: float
    all_predictions: Dict[str, float]
    imagery_source: str
    imagery_date: Optional[str]
    processed_at: str


class HealthAssessmentRequest(BaseModel):
    """Request schema for health assessment"""
    latitude: float
    longitude: float
    field_size_meters: Optional[float] = 1000
    title_deed_number: Optional[str] = None


class HealthAssessmentResponse(BaseModel):
    """Response schema for health assessment"""
    field_id: Optional[str]
    title_deed_number: Optional[str]
    location: Dict[str, float]
    ndvi_statistics: Dict[str, float]
    evi_statistics: Optional[Dict[str, float]]
    health_status: str
    healthy_percentage: float
    moderate_percentage: float
    stressed_percentage: float
    soil_moisture: float
    drought_risk: Dict[str, Any]
    weather_summary: Optional[Dict[str, Any]]
    processed_at: str


class LandVisualizationResponse(BaseModel):
    """Response schema for land visualization"""
    title_deed_number: str
    location: Dict[str, float]
    field_id: Optional[str]
    farmer_name: Optional[str]
    county: Optional[str]
    area_hectares: Optional[float]
    latest_detection: Optional[Dict[str, Any]]
    latest_health: Optional[Dict[str, Any]]
    satellite_image_url: Optional[str]  # Base64 or URL
    ndvi_image_url: Optional[str]  # NDVI visualization
    updates: List[Dict[str, Any]]
    generated_at: str


class GroundTruthRequest(BaseModel):
    """Request schema for ground truth data"""
    field_id: str
    crop_type: str
    planting_date: Optional[datetime] = None
    expected_harvest_date: Optional[datetime] = None
    crop_variety: Optional[str] = None
    confidence: Optional[float] = Field(default=1.0, ge=0, le=1)
    scout_id: Optional[str] = None
    notes: Optional[str] = None


class CropMapRequest(BaseModel):
    """Request schema for crop map generation"""
    min_latitude: float
    max_latitude: float
    min_longitude: float
    max_longitude: float
    region_name: Optional[str] = None
    region_type: Optional[str] = Field(default="custom", pattern="^(county|national|custom)$")


class CropMapResponse(BaseModel):
    """Response schema for crop map"""
    region_name: str
    region_type: str
    bounding_box: Dict[str, float]
    crop_distribution: Dict[str, Any]
    total_fields: int
    total_area_hectares: Optional[float]
    generated_at: str


class AlertResponse(BaseModel):
    """Response schema for alerts"""
    id: int
    field_id: Optional[str]
    alert_type: str
    severity: str
    message: str
    crop_type: Optional[str]
    location: Optional[Dict[str, float]]
    resolved: bool
    created_at: str


class MessageResponse(BaseModel):
    """Generic message response"""
    message: str
    status: str = "success"
