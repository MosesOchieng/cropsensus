"""
Tests for vegetation indices calculations
"""
import numpy as np
import pytest
from src.utils.vegetation_indices import VegetationIndices


def test_ndvi_calculation():
    """Test NDVI calculation"""
    # Create sample data
    red = np.array([[0.1, 0.2], [0.15, 0.25]])
    nir = np.array([[0.5, 0.6], [0.55, 0.65]])
    
    ndvi = VegetationIndices.calculate_ndvi(red, nir)
    
    # NDVI should be between -1 and 1
    assert np.all(ndvi >= -1.0)
    assert np.all(ndvi <= 1.0)
    
    # With higher NIR than Red, NDVI should be positive
    assert np.all(ndvi > 0)


def test_ndvi_health_assessment():
    """Test health assessment from NDVI"""
    # Create healthy vegetation (high NDVI)
    ndvi_healthy = np.full((10, 10), 0.7)
    
    health_map, stats = VegetationIndices.assess_health(ndvi_healthy)
    
    assert stats["healthy_percentage"] > 50
    assert "mean_ndvi" in stats
    assert "healthy_percentage" in stats
    assert "moderate_percentage" in stats
    assert "stressed_percentage" in stats


def test_evi_calculation():
    """Test EVI calculation"""
    red = np.array([[0.1, 0.2], [0.15, 0.25]])
    nir = np.array([[0.5, 0.6], [0.55, 0.65]])
    blue = np.array([[0.08, 0.18], [0.12, 0.22]])
    
    evi = VegetationIndices.calculate_evi(red, nir, blue)
    
    # EVI should be between -1 and 1
    assert np.all(evi >= -1.0)
    assert np.all(evi <= 1.0)

