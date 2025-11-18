"""
GPS and Ground Truth Data Handler
Manages GPS coordinates and field validation data from scouts
"""
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime
import geopy.distance
from shapely.geometry import Point, Polygon
import logging

logger = logging.getLogger(__name__)


@dataclass
class FieldLocation:
    """Represents a field location with GPS coordinates"""
    latitude: float
    longitude: float
    field_id: Optional[str] = None
    area_hectares: Optional[float] = None
    farmer_name: Optional[str] = None
    village: Optional[str] = None
    county: Optional[str] = None
    country: Optional[str] = None
    recorded_at: Optional[datetime] = None


@dataclass
class GroundTruth:
    """Ground truth data from field scouts"""
    field_location: FieldLocation
    crop_type: str
    planting_date: Optional[datetime] = None
    expected_harvest_date: Optional[datetime] = None
    crop_variety: Optional[str] = None
    confidence: float = 1.0  # Scout's confidence (0-1)
    scout_id: Optional[str] = None
    verified: bool = False
    notes: Optional[str] = None


class GPSHandler:
    """Handle GPS coordinates and ground truth data"""
    
    @staticmethod
    def calculate_distance(lat1: float, lon1: float, 
                          lat2: float, lon2: float) -> float:
        """
        Calculate distance between two GPS points in meters
        
        Args:
            lat1, lon1: First point coordinates
            lat2, lon2: Second point coordinates
            
        Returns:
            Distance in meters
        """
        point1 = (lat1, lon1)
        point2 = (lat2, lon2)
        return geopy.distance.distance(point1, point2).meters
    
    @staticmethod
    def create_buffer(latitude: float, longitude: float, 
                     radius_meters: float) -> Polygon:
        """
        Create a buffer around a GPS point
        
        Args:
            latitude: Center latitude
            longitude: Center longitude
            radius_meters: Buffer radius in meters
            
        Returns:
            Polygon representing the buffer
        """
        center = Point(longitude, latitude)
        # Approximate: 1 degree latitude ≈ 111km
        radius_degrees = radius_meters / 111000
        buffer = center.buffer(radius_degrees)
        return buffer
    
    @staticmethod
    def is_point_in_polygon(latitude: float, longitude: float,
                           polygon: Polygon) -> bool:
        """
        Check if a GPS point is within a polygon
        
        Args:
            latitude: Point latitude
            longitude: Point longitude
            polygon: Polygon to check
            
        Returns:
            True if point is in polygon
        """
        point = Point(longitude, latitude)
        return polygon.contains(point)
    
    @staticmethod
    def validate_coordinates(latitude: float, longitude: float) -> bool:
        """
        Validate GPS coordinates are within valid ranges
        
        Args:
            latitude: Latitude to validate (-90 to 90)
            longitude: Longitude to validate (-180 to 180)
            
        Returns:
            True if coordinates are valid
        """
        return -90 <= latitude <= 90 and -180 <= longitude <= 180
    
    @staticmethod
    def format_location(location: FieldLocation) -> Dict:
        """
        Format field location as dictionary
        
        Args:
            location: FieldLocation object
            
        Returns:
            Dictionary representation
        """
        return {
            "field_id": location.field_id,
            "latitude": location.latitude,
            "longitude": location.longitude,
            "area_hectares": location.area_hectares,
            "farmer_name": location.farmer_name,
            "village": location.village,
            "county": location.county,
            "country": location.country,
            "recorded_at": location.recorded_at.isoformat() if location.recorded_at else None
        }
    
    @staticmethod
    def format_ground_truth(ground_truth: GroundTruth) -> Dict:
        """
        Format ground truth data as dictionary
        
        Args:
            ground_truth: GroundTruth object
            
        Returns:
            Dictionary representation
        """
        return {
            "field_location": GPSHandler.format_location(ground_truth.field_location),
            "crop_type": ground_truth.crop_type,
            "planting_date": ground_truth.planting_date.isoformat() if ground_truth.planting_date else None,
            "expected_harvest_date": ground_truth.expected_harvest_date.isoformat() if ground_truth.expected_harvest_date else None,
            "crop_variety": ground_truth.crop_variety,
            "confidence": ground_truth.confidence,
            "scout_id": ground_truth.scout_id,
            "verified": ground_truth.verified,
            "notes": ground_truth.notes
        }
    
    @staticmethod
    def find_nearest_fields(latitude: float, longitude: float,
                           fields: List[FieldLocation],
                           max_distance_meters: float = 1000) -> List[Tuple[FieldLocation, float]]:
        """
        Find fields within a certain distance of a point
        
        Args:
            latitude: Center latitude
            longitude: Center longitude
            fields: List of field locations
            max_distance_meters: Maximum distance to search
            
        Returns:
            List of tuples (FieldLocation, distance_in_meters) sorted by distance
        """
        results = []
        for field in fields:
            distance = GPSHandler.calculate_distance(
                latitude, longitude,
                field.latitude, field.longitude
            )
            if distance <= max_distance_meters:
                results.append((field, distance))
        
        # Sort by distance
        results.sort(key=lambda x: x[1])
        return results

