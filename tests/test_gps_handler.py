"""
Tests for GPS handler
"""
import pytest
from src.utils.gps_handler import GPSHandler, FieldLocation


def test_validate_coordinates():
    """Test coordinate validation"""
    assert GPSHandler.validate_coordinates(0, 0) == True
    assert GPSHandler.validate_coordinates(90, 180) == True
    assert GPSHandler.validate_coordinates(-90, -180) == True
    assert GPSHandler.validate_coordinates(100, 0) == False  # Invalid latitude
    assert GPSHandler.validate_coordinates(0, 200) == False  # Invalid longitude


def test_calculate_distance():
    """Test distance calculation"""
    # Distance between Nairobi and approximate location
    distance = GPSHandler.calculate_distance(
        -1.286389, 36.817223,  # Nairobi
        -1.3, 36.82  # Nearby point (~10km)
    )
    
    # Should be reasonable distance in meters
    assert distance > 0
    assert distance < 20000  # Less than 20km


def test_field_location_format():
    """Test field location formatting"""
    from datetime import datetime
    
    location = FieldLocation(
        latitude=-1.286389,
        longitude=36.817223,
        field_id="test_field",
        farmer_name="Test Farmer",
        recorded_at=datetime.now()
    )
    
    formatted = GPSHandler.format_location(location)
    
    assert formatted["latitude"] == -1.286389
    assert formatted["longitude"] == 36.817223
    assert formatted["field_id"] == "test_field"
    assert formatted["farmer_name"] == "Test Farmer"

