"""
Database Models for CROPSENSUS
"""
from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, DateTime, JSON, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime
from typing import Optional

from config import settings

Base = declarative_base()


class Field(Base):
    """Field location and metadata"""
    __tablename__ = "fields"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(String, unique=True, index=True)
    title_deed_number = Column(String, index=True)  # Kenya title deed number
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    area_hectares = Column(Float)
    farmer_name = Column(String)
    farmer_email = Column(String, index=True)  # Farmer email for notifications
    farmer_phone = Column(String)  # Farmer phone number
    village = Column(String)
    county = Column(String)
    country = Column(String, default="Kenya")
    parcel_number = Column(String)
    email_verified = Column(Boolean, default=False)  # Email verification status
    verification_code = Column(String)  # Verification code
    verified_at = Column(DateTime)  # When email was verified
    registered_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class GroundTruth(Base):
    """Ground truth data from field scouts"""
    __tablename__ = "ground_truth"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(String, index=True)
    crop_type = Column(String, nullable=False)
    planting_date = Column(DateTime)
    expected_harvest_date = Column(DateTime)
    crop_variety = Column(String)
    confidence = Column(Float, default=1.0)
    scout_id = Column(String)
    verified = Column(Boolean, default=False)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class CropDetection(Base):
    """Crop detection results from ML models"""
    __tablename__ = "crop_detections"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(String, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    crop_type = Column(String, nullable=False)
    confidence = Column(Float, nullable=False)
    detection_method = Column(String)  # 'ml_model', 'ground_truth', 'manual'
    imagery_source = Column(String)  # 'sentinel2', 'landsat', 'planet'
    imagery_date = Column(DateTime)
    model_version = Column(String)
    all_predictions = Column(JSON)  # Store all crop probabilities
    created_at = Column(DateTime, default=datetime.utcnow)


class CropHealth(Base):
    """Crop health monitoring data"""
    __tablename__ = "crop_health"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(String, index=True)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    ndvi_mean = Column(Float)
    ndvi_median = Column(Float)
    evi_mean = Column(Float)
    health_status = Column(String)  # 'healthy', 'moderate', 'stressed'
    healthy_percentage = Column(Float)
    moderate_percentage = Column(Float)
    stressed_percentage = Column(Float)
    soil_moisture = Column(Float)
    drought_risk = Column(String)
    weather_data = Column(JSON)
    imagery_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)


class CropMap(Base):
    """Regional crop maps"""
    __tablename__ = "crop_maps"
    
    id = Column(Integer, primary_key=True, index=True)
    region_name = Column(String, index=True)
    region_type = Column(String)  # 'county', 'national', 'custom'
    bounding_box = Column(JSON)  # {'min_lat', 'max_lat', 'min_lon', 'max_lon'}
    crop_distribution = Column(JSON)  # {crop_type: count/percentage}
    total_area_hectares = Column(Float)
    imagery_date = Column(DateTime)
    map_data = Column(JSON)  # Detailed map data
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Alert(Base):
    """System alerts and notifications"""
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    field_id = Column(String, index=True)
    alert_type = Column(String)  # 'drought', 'pest', 'disease', 'harvest_time', 'stress'
    severity = Column(String)  # 'low', 'moderate', 'high', 'critical'
    message = Column(Text, nullable=False)
    crop_type = Column(String)
    location = Column(JSON)
    alert_metadata = Column(JSON)  # Renamed from 'metadata' to avoid SQLAlchemy conflict
    resolved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)


# Database setup
engine = create_engine(settings.DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Session:
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)

