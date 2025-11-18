"""
Kenya Land Registry Integration
Maps land title deed numbers to GPS coordinates
"""
from typing import Dict, Optional, Tuple
import logging

logger = logging.getLogger(__name__)


class KenyaLandRegistry:
    """
    Kenya Land Registry Service
    
    Maps title deed numbers to GPS coordinates.
    In production, this would integrate with Kenya's e-Citizen or Ardhisasa system.
    """
    
    # Example title deed to GPS mapping (for demonstration)
    # In production, integrate with:
    # - e-Citizen API (https://www.ecitizen.go.ke/)
    # - Ardhisasa System (https://ardhisasa.lands.go.ke/)
    # - County land registries
    
    # Sample data structure for title deed mapping
    # Format: "Title Deed Number": {"latitude": float, "longitude": float, "county": str, "area_hectares": float}
    TITLE_DEED_DATABASE = {
        # Example entries (replace with actual integration)
        "LR209/75/1234": {
            "latitude": -1.286389,
            "longitude": 36.817223,
            "county": "Nairobi",
            "area_hectares": 2.5,
            "owner_name": "Example Farmer",
            "parcel_number": "209/75/1234"
        },
        "LR1234/567": {
            "latitude": -0.303099,
            "longitude": 36.080025,
            "county": "Nakuru",
            "area_hectares": 5.0,
            "owner_name": "Example Farmer 2",
            "parcel_number": "1234/567"
        }
    }
    
    @classmethod
    def lookup_title_deed(cls, title_deed_number: str) -> Optional[Dict]:
        """
        Lookup title deed number and return location data
        
        Args:
            title_deed_number: Kenya title deed number (e.g., "LR209/75/1234")
            
        Returns:
            Dictionary with location and land information, or None if not found
        """
        # Clean title deed number
        title_deed_clean = title_deed_number.strip().upper()
        
        # Check in sample database
        if title_deed_clean in cls.TITLE_DEED_DATABASE:
            data = cls.TITLE_DEED_DATABASE[title_deed_clean].copy()
            data["title_deed_number"] = title_deed_clean
            return data
        
        # In production, integrate with Kenya land registry APIs:
        # - e-Citizen API
        # - Ardhisasa API
        # - County land registry APIs
        
        logger.warning(f"Title deed {title_deed_number} not found in database. "
                      "In production, integrate with Kenya land registry APIs.")
        
        return None
    
    @classmethod
    def register_title_deed(cls, title_deed_number: str, latitude: float, 
                           longitude: float, county: str,
                           area_hectares: Optional[float] = None,
                           owner_name: Optional[str] = None,
                           parcel_number: Optional[str] = None) -> bool:
        """
        Register a title deed with its location
        
        Args:
            title_deed_number: Title deed number
            latitude: GPS latitude
            longitude: GPS longitude
            county: County name
            area_hectares: Land area in hectares
            owner_name: Owner name
            parcel_number: Parcel number
            
        Returns:
            True if registered successfully
        """
        title_deed_clean = title_deed_number.strip().upper()
        
        cls.TITLE_DEED_DATABASE[title_deed_clean] = {
            "latitude": latitude,
            "longitude": longitude,
            "county": county,
            "area_hectares": area_hectares,
            "owner_name": owner_name,
            "parcel_number": parcel_number or title_deed_clean
        }
        
        logger.info(f"Registered title deed: {title_deed_clean}")
        return True
    
    @classmethod
    def validate_title_deed_format(cls, title_deed_number: str) -> bool:
        """
        Validate Kenya title deed number format
        
        Format examples:
        - LR209/75/1234 (Land Registration)
        - LR1234/567
        - CR123/45 (County Registry)
        
        Args:
            title_deed_number: Title deed number to validate
            
        Returns:
            True if format is valid
        """
        title_deed_clean = title_deed_number.strip().upper()
        
        # Basic validation for Kenya title deed format
        # LR = Land Registration, CR = County Registry
        if title_deed_clean.startswith("LR") or title_deed_clean.startswith("CR"):
            parts = title_deed_clean[2:].split("/")  # Remove prefix
            if len(parts) >= 2:  # At least 2 parts separated by /
                return True
        
        return False

