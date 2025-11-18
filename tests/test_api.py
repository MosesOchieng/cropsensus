"""
Basic API tests for CROPSENSUS
"""
import pytest
import sys
import os
from fastapi.testclient import TestClient

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from main import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/api/v1/")
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert "CROPSENSUS" in response.json()["message"]


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_detect_endpoint_invalid_coordinates():
    """Test crop detection with invalid coordinates"""
    response = client.post(
        "/api/v1/detect",
        json={
            "latitude": 100,  # Invalid latitude
            "longitude": 200,  # Invalid longitude
            "field_size_meters": 1000
        }
    )
    assert response.status_code in [400, 422]  # Validation error


def test_health_endpoint_invalid_coordinates():
    """Test health assessment with invalid coordinates"""
    response = client.post(
        "/api/v1/health",
        json={
            "latitude": 100,  # Invalid latitude
            "longitude": 200,  # Invalid longitude
            "field_size_meters": 1000
        }
    )
    assert response.status_code in [400, 422]  # Validation error


def test_create_field():
    """Test field creation"""
    response = client.post(
        "/api/v1/fields",
        json={
            "latitude": -1.286389,
            "longitude": 36.817223,
            "farmer_name": "Test Farmer",
            "village": "Test Village"
        }
    )
    # May fail if field already exists, which is acceptable
    assert response.status_code in [200, 400]


def test_get_alerts():
    """Test getting alerts"""
    response = client.get("/api/v1/alerts")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

