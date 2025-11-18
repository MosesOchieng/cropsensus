"""
Vegetation Indices Calculator
Calculates NDVI, EVI, and other vegetation indices from satellite imagery
"""
import numpy as np
from typing import Dict, Optional, Tuple

# Optional rasterio import (not required for basic calculations)
try:
    import rasterio
    from rasterio.windows import Window
    HAS_RASTERIO = True
except ImportError:
    HAS_RASTERIO = False
    rasterio = None
    Window = None


class VegetationIndices:
    """Calculate various vegetation indices from satellite imagery"""
    
    @staticmethod
    def calculate_ndvi(red_band: np.ndarray, nir_band: np.ndarray) -> np.ndarray:
        """
        Calculate Normalized Difference Vegetation Index (NDVI)
        
        NDVI = (NIR - Red) / (NIR + Red)
        
        Args:
            red_band: Red band (typically Band 4 for Sentinel-2, Band 3 for Landsat)
            nir_band: Near-infrared band (typically Band 8 for Sentinel-2, Band 4 for Landsat)
            
        Returns:
            NDVI array with values between -1 and 1
        """
        # Avoid division by zero
        denominator = nir_band.astype(float) + red_band.astype(float)
        denominator = np.where(denominator == 0, np.nan, denominator)
        
        ndvi = (nir_band.astype(float) - red_band.astype(float)) / denominator
        
        # Clip values to valid range
        ndvi = np.clip(ndvi, -1.0, 1.0)
        
        return ndvi
    
    @staticmethod
    def calculate_evi(red_band: np.ndarray, nir_band: np.ndarray, 
                     blue_band: np.ndarray, 
                     L: float = 1.0, C1: float = 6.0, C2: float = 7.5, 
                     G: float = 2.5) -> np.ndarray:
        """
        Calculate Enhanced Vegetation Index (EVI)
        
        EVI = G * ((NIR - Red) / (NIR + C1 * Red - C2 * Blue + L))
        
        Args:
            red_band: Red band
            nir_band: Near-infrared band
            blue_band: Blue band
            L: Canopy background adjustment factor (default: 1.0)
            C1, C2: Coefficients for aerosol resistance
            G: Gain factor (default: 2.5)
            
        Returns:
            EVI array
        """
        # Avoid division by zero
        denominator = (nir_band.astype(float) + 
                      C1 * red_band.astype(float) - 
                      C2 * blue_band.astype(float) + L)
        denominator = np.where(denominator == 0, np.nan, denominator)
        
        evi = G * ((nir_band.astype(float) - red_band.astype(float)) / denominator)
        
        # Clip values to reasonable range
        evi = np.clip(evi, -1.0, 1.0)
        
        return evi
    
    @staticmethod
    def calculate_ndwi(nir_band: np.ndarray, swir_band: np.ndarray) -> np.ndarray:
        """
        Calculate Normalized Difference Water Index (NDWI)
        
        NDWI = (NIR - SWIR) / (NIR + SWIR)
        
        Args:
            nir_band: Near-infrared band
            swir_band: Shortwave infrared band
            
        Returns:
            NDWI array
        """
        denominator = nir_band.astype(float) + swir_band.astype(float)
        denominator = np.where(denominator == 0, np.nan, denominator)
        
        ndwi = (nir_band.astype(float) - swir_band.astype(float)) / denominator
        ndwi = np.clip(ndwi, -1.0, 1.0)
        
        return ndwi
    
    @staticmethod
    def calculate_savi(red_band: np.ndarray, nir_band: np.ndarray, 
                      L: float = 0.5) -> np.ndarray:
        """
        Calculate Soil-Adjusted Vegetation Index (SAVI)
        
        SAVI = ((NIR - Red) / (NIR + Red + L)) * (1 + L)
        
        Args:
            red_band: Red band
            nir_band: Near-infrared band
            L: Soil brightness correction factor (0.5 for mixed vegetation)
            
        Returns:
            SAVI array
        """
        denominator = nir_band.astype(float) + red_band.astype(float) + L
        denominator = np.where(denominator == 0, np.nan, denominator)
        
        savi = ((nir_band.astype(float) - red_band.astype(float)) / denominator) * (1 + L)
        savi = np.clip(savi, -1.0, 1.0)
        
        return savi
    
    @staticmethod
    def assess_health(ndvi: np.ndarray, 
                     healthy_threshold: float = 0.6,
                     stressed_threshold: float = 0.3) -> Tuple[np.ndarray, Dict]:
        """
        Assess crop health based on NDVI values
        
        Args:
            ndvi: NDVI array
            healthy_threshold: NDVI threshold for healthy crops
            stressed_threshold: NDVI threshold for stressed crops
            
        Returns:
            Tuple of (health_classification, statistics_dict)
            health_classification: 0 = stressed, 1 = moderate, 2 = healthy
        """
        # Create health classification
        health_map = np.zeros_like(ndvi, dtype=np.int8)
        health_map[ndvi >= healthy_threshold] = 2  # Healthy
        health_map[(ndvi >= stressed_threshold) & (ndvi < healthy_threshold)] = 1  # Moderate
        health_map[ndvi < stressed_threshold] = 0  # Stressed
        
        # Calculate statistics
        valid_mask = ~np.isnan(ndvi)
        valid_ndvi = ndvi[valid_mask]
        
        if len(valid_ndvi) > 0:
            stats = {
                "mean_ndvi": float(np.mean(valid_ndvi)),
                "median_ndvi": float(np.median(valid_ndvi)),
                "std_ndvi": float(np.std(valid_ndvi)),
                "min_ndvi": float(np.min(valid_ndvi)),
                "max_ndvi": float(np.max(valid_ndvi)),
                "healthy_percentage": float(np.sum(health_map[valid_mask] == 2) / len(valid_ndvi) * 100),
                "moderate_percentage": float(np.sum(health_map[valid_mask] == 1) / len(valid_ndvi) * 100),
                "stressed_percentage": float(np.sum(health_map[valid_mask] == 0) / len(valid_ndvi) * 100),
            }
        else:
            stats = {
                "mean_ndvi": 0.0,
                "median_ndvi": 0.0,
                "std_ndvi": 0.0,
                "min_ndvi": 0.0,
                "max_ndvi": 0.0,
                "healthy_percentage": 0.0,
                "moderate_percentage": 0.0,
                "stressed_percentage": 0.0,
            }
        
        return health_map, stats

