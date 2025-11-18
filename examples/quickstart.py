"""
Quick Start Example for CROPSENSUS API
This script demonstrates how to use the CROPSENSUS API to detect crops and assess health.
"""
import asyncio
import httpx
import json


API_BASE_URL = "http://localhost:8000/api/v1"


async def detect_crop(latitude: float, longitude: float, field_size_meters: float = 1000):
    """
    Detect crop type in a field
    
    Args:
        latitude: Field latitude
        longitude: Field longitude
        field_size_meters: Size of field in meters
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_BASE_URL}/detect",
            json={
                "latitude": latitude,
                "longitude": longitude,
                "field_size_meters": field_size_meters
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print("\n🌾 Crop Detection Result:")
            print(f"   Location: {data['location']['latitude']}, {data['location']['longitude']}")
            print(f"   Detected Crop: {data['crop_type']}")
            print(f"   Confidence: {data['confidence']:.2%}")
            print(f"   Imagery Source: {data['imagery_source']}")
            print(f"\n   All Predictions:")
            for crop, prob in sorted(data['all_predictions'].items(), 
                                    key=lambda x: x[1], reverse=True):
                print(f"      {crop}: {prob:.2%}")
            return data
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return None


async def assess_health(latitude: float, longitude: float, field_size_meters: float = 1000):
    """
    Assess crop health
    
    Args:
        latitude: Field latitude
        longitude: Field longitude
        field_size_meters: Size of field in meters
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_BASE_URL}/health",
            json={
                "latitude": latitude,
                "longitude": longitude,
                "field_size_meters": field_size_meters
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print("\n🏥 Crop Health Assessment:")
            print(f"   Location: {data['location']['latitude']}, {data['location']['longitude']}")
            print(f"   Health Status: {data['health_status'].upper()}")
            print(f"\n   NDVI Statistics:")
            stats = data['ndvi_statistics']
            print(f"      Mean NDVI: {stats['mean_ndvi']:.3f}")
            print(f"      Healthy: {stats['healthy_percentage']:.1f}%")
            print(f"      Moderate: {stats['moderate_percentage']:.1f}%")
            print(f"      Stressed: {stats['stressed_percentage']:.1f}%")
            print(f"\n   Environmental:")
            print(f"      Soil Moisture: {data['soil_moisture']:.2%}")
            if data.get('drought_risk'):
                drought = data['drought_risk']
                print(f"      Drought Risk: {drought['risk_level'].upper()} (score: {drought['score']:.2f})")
                if drought.get('factors'):
                    print(f"      Risk Factors:")
                    for factor in drought['factors']:
                        print(f"         - {factor}")
            return data
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return None


async def register_field(latitude: float, longitude: float, 
                        farmer_name: str = None, village: str = None):
    """
    Register a new field
    
    Args:
        latitude: Field latitude
        longitude: Field longitude
        farmer_name: Name of farmer (optional)
        village: Village name (optional)
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_BASE_URL}/fields",
            json={
                "latitude": latitude,
                "longitude": longitude,
                "farmer_name": farmer_name,
                "village": village
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n✅ {data['message']}")
            return data
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return None


async def generate_crop_map(min_lat: float, max_lat: float,
                           min_lon: float, max_lon: float,
                           region_name: str = "Custom Region"):
    """
    Generate crop map for a region
    
    Args:
        min_lat: Minimum latitude
        max_lat: Maximum latitude
        min_lon: Minimum longitude
        max_lon: Maximum longitude
        region_name: Name of the region
    """
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{API_BASE_URL}/map",
            json={
                "min_latitude": min_lat,
                "max_latitude": max_lat,
                "min_longitude": min_lon,
                "max_longitude": max_lon,
                "region_name": region_name,
                "region_type": "custom"
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            print("\n🗺️  Crop Map Generated:")
            print(f"   Region: {data['region_name']}")
            print(f"   Total Fields: {data['total_fields']}")
            print(f"\n   Crop Distribution:")
            for crop, info in sorted(data['crop_distribution'].items(),
                                    key=lambda x: x[1]['count'], reverse=True):
                print(f"      {crop}: {info['count']} fields")
            return data
        else:
            print(f"❌ Error: {response.status_code} - {response.text}")
            return None


async def main():
    """Main example function"""
    print("🌾 CROPSENSUS Quick Start Example")
    print("=" * 50)
    
    # Example: Nairobi, Kenya coordinates
    # You can change these to any location you want to test
    latitude = -1.286389  # Nairobi latitude
    longitude = 36.817223  # Nairobi longitude
    
    print(f"\n📍 Testing with location: {latitude}, {longitude} (Nairobi, Kenya)")
    
    # 1. Register a field
    print("\n1️⃣  Registering field...")
    await register_field(latitude, longitude, farmer_name="John Doe", village="Nairobi")
    
    # 2. Detect crop
    print("\n2️⃣  Detecting crop...")
    detection = await detect_crop(latitude, longitude)
    
    # 3. Assess health
    print("\n3️⃣  Assessing crop health...")
    health = await assess_health(latitude, longitude)
    
    # 4. Generate crop map (if you have multiple detections)
    print("\n4️⃣  Generating crop map...")
    # Expand area slightly to include nearby fields
    await generate_crop_map(
        min_lat=latitude - 0.1,
        max_lat=latitude + 0.1,
        min_lon=longitude - 0.1,
        max_lon=longitude + 0.1,
        region_name="Nairobi Test Region"
    )
    
    print("\n✅ Example completed!")
    print("\n📚 For more information, visit:")
    print("   - API Docs: http://localhost:8000/docs")
    print("   - ReDoc: http://localhost:8000/redoc")


if __name__ == "__main__":
    # Make sure the API is running before executing this script
    print("⚠️  Make sure CROPSENSUS API is running on http://localhost:8000")
    print("   Run: python -m src.main or python run.py\n")
    
    asyncio.run(main())

