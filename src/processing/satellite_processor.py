"""
Satellite Imagery Processing Module
Handles data acquisition and processing from Sentinel, Landsat, and Planet
"""
import os
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import numpy as np
import logging

# Optional imports for satellite processing
try:
    import rasterio
    from rasterio.warp import transform_bounds
    from rasterio.crs import CRS
    HAS_RASTERIO = True
except ImportError:
    HAS_RASTERIO = False
    CRS = None

try:
    from sentinelhub import SHConfig, BBox, CRS as SHCRS, DataCollection, MimeType
    from sentinelhub import SentinelHubRequest, SentinelHubDownloadClient
    HAS_SENTINELHUB = True
except ImportError:
    HAS_SENTINELHUB = False
    SHConfig = None
    BBox = None
    SHCRS = None

try:
    import geopandas as gpd
    HAS_GEOPANDAS = True
except ImportError:
    HAS_GEOPANDAS = False

try:
    from shapely.geometry import box, Point, Polygon
    HAS_SHAPELY = True
except ImportError:
    HAS_SHAPELY = False
    box = None
    Point = None
    Polygon = None

from config import settings

logger = logging.getLogger(__name__)


class SatelliteProcessor:
    """Process satellite imagery from multiple sources"""
    
    def __init__(self):
        """Initialize satellite processor with API configurations"""
        self.sentinel_config = self._setup_sentinel_hub()
        self.planet_api_key = settings.PLANET_API_KEY
        self.nasa_credentials = {
            "username": settings.NASA_EARTHDATA_USERNAME,
            "password": settings.NASA_EARTHDATA_PASSWORD
        }
    
    def _setup_sentinel_hub(self) -> Optional[SHConfig]:
        """Setup Sentinel Hub configuration"""
        if settings.SENTINELHUB_CLIENT_ID and settings.SENTINELHUB_CLIENT_SECRET:
            config = SHConfig()
            config.sh_client_id = settings.SENTINELHUB_CLIENT_ID
            config.sh_client_secret = settings.SENTINELHUB_CLIENT_SECRET
            config.instance_id = settings.SENTINELHUB_INSTANCE_ID
            return config
        return None
    
    def get_bounds(self, latitude: float, longitude: float, 
                   size_meters: float = 1000) -> Tuple[Optional[object], Optional[object]]:
        """
        Get bounding box around a point
        
        Args:
            latitude: Center latitude
            longitude: Center longitude
            size_meters: Size of bounding box in meters
            
        Returns:
            Tuple of (BBox, CRS) or (None, None) if dependencies missing
        """
        if not HAS_SHAPELY or not HAS_SENTINELHUB:
            logger.warning("Shapely or SentinelHub not available. Cannot create bounds.")
            return None, None
        
        # Create point and buffer
        point = Point(longitude, latitude)
        # Convert meters to approximate degrees (rough approximation)
        buffer_degrees = size_meters / 111000  # 1 degree ≈ 111km
        bbox = box(point.x - buffer_degrees, point.y - buffer_degrees,
                   point.x + buffer_degrees, point.y + buffer_degrees)
        
        # Create Sentinel Hub BBox
        bbox_sh = BBox(bbox=bbox.bounds, crs=SHCRS.WGS84)
        
        if HAS_RASTERIO:
            crs_obj = CRS.from_epsg(4326)
        else:
            crs_obj = None
        
        return bbox_sh, crs_obj
    
    def fetch_sentinel2_data(self, bbox: Optional[object], 
                            start_date: datetime,
                            end_date: datetime,
                            max_cloud_cover: float = 0.1) -> Optional[Dict]:
        """
        Fetch Sentinel-2 data for a given area and time period
        
        Args:
            bbox: Bounding box
            start_date: Start date for imagery
            end_date: End date for imagery
            max_cloud_cover: Maximum allowed cloud coverage (0-1)
            
        Returns:
            Dictionary with bands data or None
        """
        if not HAS_SENTINELHUB:
            logger.warning("SentinelHub package not installed. Install with: pip install sentinelhub")
            return None
        
        if not self.sentinel_config:
            logger.warning("Sentinel Hub credentials not configured")
            return None
        
        try:
            # Define the request
            evalscript = """
            //VERSION=3
            function setup() {
                return {
                    input: [{
                        bands: ["B02", "B03", "B04", "B08", "B11", "B12"],
                        units: "DN"
                    }],
                    output: {
                        bands: 6,
                        sampleType: "UINT16"
                    }
                };
            }
            
            function evaluatePixel(sample) {
                return [sample.B02, sample.B03, sample.B04, sample.B08, sample.B11, sample.B12];
            }
            """
            
            request = SentinelHubRequest(
                evalscript=evalscript,
                input_data=[
                    SentinelHubRequest.input_data(
                        data_collection=DataCollection.SENTINEL2_L2A,
                        time_interval=(start_date, end_date),
                        other_args={
                            "dataFilter": {
                                "maxCloudCoverage": int(max_cloud_cover * 100)
                            }
                        }
                    )
                ],
                responses=[
                    SentinelHubRequest.output_response("default", MimeType.TIFF)
                ],
                bbox=bbox,
                size=[512, 512],
                config=self.sentinel_config
            )
            
            data = request.get_data()[0]
            
            return {
                "blue": data[:, :, 0],
                "green": data[:, :, 1],
                "red": data[:, :, 2],
                "nir": data[:, :, 3],
                "swir1": data[:, :, 4],
                "swir2": data[:, :, 5],
                "source": "sentinel2",
                "acquisition_date": start_date.isoformat(),
                "resolution": settings.SENTINEL_RESOLUTION
            }
        
        except Exception as e:
            logger.error(f"Error fetching Sentinel-2 data: {e}")
            return None
    
    def fetch_landsat_data(self, bbox: Optional[object],
                          start_date: datetime,
                          end_date: datetime) -> Optional[Dict]:
        """
        Fetch Landsat data for a given area and time period
        
        Args:
            bbox: Bounding box
            start_date: Start date for imagery
            end_date: End date for imagery
            
        Returns:
            Dictionary with bands data or None
        """
        # Placeholder for Landsat integration
        # In production, use USGS EarthExplorer API or similar
        logger.info("Landsat data fetching not yet implemented")
        return None
    
    def fetch_planet_data(self, bbox: Optional[object],
                         start_date: datetime,
                         end_date: datetime) -> Optional[Dict]:
        """
        Fetch Planet data for a given area and time period
        
        Args:
            bbox: Bounding box
            start_date: Start date for imagery
            end_date: End date for imagery
            
        Returns:
            Dictionary with bands data or None
        """
        # Placeholder for Planet integration
        # In production, use Planet API
        logger.info("Planet data fetching not yet implemented")
        return None
    
    def get_latest_imagery(self, latitude: float, longitude: float,
                          size_meters: float = 1000,
                          days_back: int = 30) -> Optional[Dict]:
        """
        Get the latest available imagery for a location
        
        Args:
            latitude: Center latitude
            longitude: Center longitude
            size_meters: Size of area to fetch
            days_back: How many days back to search
            
        Returns:
            Dictionary with imagery data or None
        """
        bbox, crs = self.get_bounds(latitude, longitude, size_meters)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days_back)
        
        # Try Sentinel-2 first
        data = self.fetch_sentinel2_data(bbox, start_date, end_date)
        
        if data:
            return data
        
        # Fallback to other sources if needed
        # data = self.fetch_landsat_data(bbox, start_date, end_date)
        # data = self.fetch_planet_data(bbox, start_date, end_date)
        
        return None
    
    def process_field(self, latitude: float, longitude: float,
                     field_size_meters: float = 100) -> Optional[Dict]:
        """
        Process satellite imagery for a specific field
        
        Args:
            latitude: Field center latitude
            longitude: Field center longitude
            field_size_meters: Size of field in meters
            
        Returns:
            Dictionary with processed imagery and metadata
        """
        imagery = self.get_latest_imagery(latitude, longitude, field_size_meters)
        
        if not imagery:
            return None
        
        return {
            "location": {
                "latitude": latitude,
                "longitude": longitude
            },
            "imagery": imagery,
            "processed_at": datetime.now().isoformat()
        }

