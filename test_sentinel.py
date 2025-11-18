#!/usr/bin/env python3
"""
Test script for Sentinel Hub API connection
"""
import sys
import os
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from sentinelhub import SHConfig, BBox, CRS as SHCRS, DataCollection
    from sentinelhub import SentinelHubRequest, MimeType
    from config import settings
    HAS_SENTINELHUB = True
except ImportError:
    print("❌ Sentinel Hub package not installed")
    print("   Install with: pip install sentinelhub")
    sys.exit(1)


def test_sentinel_config():
    """Test Sentinel Hub configuration"""
    print("🔍 Checking Sentinel Hub Configuration...")
    print()
    
    # Check credentials
    client_id = settings.SENTINELHUB_CLIENT_ID
    client_secret = settings.SENTINELHUB_CLIENT_SECRET
    instance_id = settings.SENTINELHUB_INSTANCE_ID
    
    if not client_id:
        print("❌ SENTINELHUB_CLIENT_ID not set in .env file")
        return False
    
    if not client_secret:
        print("❌ SENTINELHUB_CLIENT_SECRET not set in .env file")
        return False
    
    if not instance_id:
        print("❌ SENTINELHUB_INSTANCE_ID not set in .env file")
        return False
    
    print("✅ All credentials found in .env")
    print(f"   Client ID: {client_id[:10]}...")
    print(f"   Instance ID: {instance_id[:8]}...")
    print()
    
    # Setup config
    config = SHConfig()
    config.sh_client_id = client_id
    config.sh_client_secret = client_secret
    config.instance_id = instance_id
    
    return config


def test_api_connection(config):
    """Test API connection by fetching a small image"""
    print("🔄 Testing API connection...")
    print("   This may take a moment...")
    print()
    
    try:
        # Test location (Nairobi, Kenya - small area)
        bbox = BBox(bbox=[36.8, -1.3, 36.82, -1.28], crs=SHCRS.WGS84)
        
        # Simple evalscript for testing
        evalscript = """
        //VERSION=3
        function setup() {
            return {
                input: [{
                    bands: ["B02", "B03", "B04", "B08"],
                    units: "DN"
                }],
                output: {
                    bands: 4,
                    sampleType: "UINT16"
                }
            };
        }
        function evaluatePixel(sample) {
            return [sample.B02, sample.B03, sample.B04, sample.B08];
        }
        """
        
        # Get date range (last 30 days)
        end_date = datetime.now()
        start_date = end_date - timedelta(days=30)
        
        # Create request
        request = SentinelHubRequest(
            evalscript=evalscript,
            input_data=[
                SentinelHubRequest.input_data(
                    data_collection=DataCollection.SENTINEL2_L2A,
                    time_interval=(start_date, end_date),
                    other_args={
                        "dataFilter": {
                            "maxCloudCoverage": 20  # Allow up to 20% clouds for testing
                        }
                    }
                )
            ],
            responses=[
                SentinelHubRequest.output_response("default", MimeType.TIFF)
            ],
            bbox=bbox,
            size=[256, 256],  # Small size for testing
            config=config
        )
        
        print("   Fetching Sentinel-2 data...")
        data = request.get_data()[0]
        
        print()
        print("✅ SUCCESS! API connection working")
        print(f"   Received data shape: {data.shape}")
        print(f"   Bands: Blue, Green, Red, NIR")
        print(f"   Data type: {data.dtype}")
        print()
        
        return True
        
    except Exception as e:
        print()
        print(f"❌ ERROR: {str(e)}")
        print()
        print("Possible issues:")
        print("  - Incorrect credentials")
        print("  - Instance ID wrong")
        print("  - No quota/credits available")
        print("  - Network connection issue")
        print()
        return False


def main():
    """Main test function"""
    print("=" * 60)
    print("🛰️  Sentinel Hub API Connection Test")
    print("=" * 60)
    print()
    
    # Test configuration
    config = test_sentinel_config()
    if not config:
        print("❌ Configuration failed. Please check your .env file.")
        sys.exit(1)
    
    print()
    
    # Test API connection
    success = test_api_connection(config)
    
    if success:
        print("=" * 60)
        print("✅ All tests passed!")
        print("   Your Sentinel Hub API is ready to use with CROPSENSUS")
        print("=" * 60)
        return 0
    else:
        print("=" * 60)
        print("❌ Tests failed. Please check the errors above.")
        print("=" * 60)
        return 1


if __name__ == "__main__":
    sys.exit(main())

