"""
Configuration settings for CROPSENSUS
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "CROPSENSUS"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_PREFIX: str = "/api/v1"
    
    # Database
    DATABASE_URL: str = "postgresql://user:password@localhost/cropsensus"
    
    # Sentinel Hub
    SENTINELHUB_CLIENT_ID: Optional[str] = None
    SENTINELHUB_CLIENT_SECRET: Optional[str] = None
    SENTINELHUB_INSTANCE_ID: Optional[str] = None
    
    # Planet API
    PLANET_API_KEY: Optional[str] = None
    
    # NASA Earthdata (Landsat)
    NASA_EARTHDATA_USERNAME: Optional[str] = None
    NASA_EARTHDATA_PASSWORD: Optional[str] = None
    
    # Weather API
    OPENWEATHER_API_KEY: Optional[str] = None
    
    # Twilio WhatsApp Configuration
    TWILIO_ACCOUNT_SID: Optional[str] = None
    TWILIO_AUTH_TOKEN: Optional[str] = None
    TWILIO_WHATSAPP_NUMBER: Optional[str] = None
    TWILIO_WEBHOOK_URL: Optional[str] = None
    
    # Email Configuration
    SMTP_SERVER: str = "smtp.gmail.com"
    SMTP_PORT: int = 587
    EMAIL_USER: Optional[str] = None
    EMAIL_PASSWORD: Optional[str] = None
    FROM_EMAIL: str = "noreply@cropsensus.com"
    
    # Model paths
    MODEL_DIR: str = "data/models"
    CROP_CLASSIFIER_MODEL: str = "crop_classifier.h5"
    HEALTH_MONITOR_MODEL: str = "health_monitor.pkl"
    
    # Data paths
    DATA_DIR: str = "data"
    RAW_DATA_DIR: str = "data/raw"
    PROCESSED_DATA_DIR: str = "data/processed"
    
    # Processing settings
    NDVI_THRESHOLD_HEALTHY: float = 0.6
    NDVI_THRESHOLD_STRESSED: float = 0.3
    CROP_CONFIDENCE_THRESHOLD: float = 0.7
    
    # Supported crops
    SUPPORTED_CROPS: list = [
        "tea", "wheat", "maize", "sugarcane", "potatoes", 
        "beans", "vegetables", "rice", "barley", "sorghum"
    ]
    
    # Satellite settings
    SENTINEL_RESOLUTION: int = 10  # meters
    LANDSAT_RESOLUTION: int = 30  # meters
    PLANET_RESOLUTION: float = 3.0  # meters
    
    # Time windows
    UPDATE_INTERVAL_DAYS: int = 7
    MIN_CLOUD_COVERAGE: float = 0.1  # 10% max cloud coverage
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

