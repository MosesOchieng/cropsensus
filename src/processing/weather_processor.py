"""
Weather and Soil Moisture Data Processor
Integrates weather and environmental data for crop monitoring
"""
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import logging
import httpx
import asyncio

from config import settings

logger = logging.getLogger(__name__)


class WeatherProcessor:
    """Process weather and soil moisture data"""
    
    def __init__(self):
        """Initialize weather processor"""
        self.openweather_api_key = settings.OPENWEATHER_API_KEY
        self.base_url = "https://api.openweathermap.org/data/2.5"
    
    async def get_weather_data(self, latitude: float, longitude: float,
                              days_back: int = 7) -> Optional[Dict]:
        """
        Get weather data for a location
        
        Args:
            latitude: Location latitude
            longitude: Location longitude
            days_back: Number of days of historical data to fetch
            
        Returns:
            Dictionary with weather data
        """
        if not self.openweather_api_key:
            logger.warning("OpenWeather API key not configured")
            return None
        
        try:
            # Get current weather
            async with httpx.AsyncClient() as client:
                url = f"{self.base_url}/weather"
                params = {
                    "lat": latitude,
                    "lon": longitude,
                    "appid": self.openweather_api_key,
                    "units": "metric"
                }
                response = await client.get(url, params=params)
                response.raise_for_status()
                current_data = response.json()
            
            # Get forecast (5 days)
            async with httpx.AsyncClient() as client:
                url = f"{self.base_url}/forecast"
                params = {
                    "lat": latitude,
                    "lon": longitude,
                    "appid": self.openweather_api_key,
                    "units": "metric"
                }
                response = await client.get(url, params=params)
                response.raise_for_status()
                forecast_data = response.json()
            
            # Parse data
            weather_info = {
                "location": {
                    "latitude": latitude,
                    "longitude": longitude
                },
                "current": {
                    "temperature": current_data["main"]["temp"],
                    "humidity": current_data["main"]["humidity"],
                    "pressure": current_data["main"]["pressure"],
                    "precipitation": current_data.get("rain", {}).get("1h", 0),
                    "wind_speed": current_data["wind"]["speed"],
                    "wind_direction": current_data["wind"].get("deg", 0),
                    "clouds": current_data["clouds"]["all"],
                    "description": current_data["weather"][0]["description"],
                    "timestamp": datetime.now().isoformat()
                },
                "forecast": [
                    {
                        "date": item["dt_txt"],
                        "temperature": item["main"]["temp"],
                        "humidity": item["main"]["humidity"],
                        "precipitation": item.get("rain", {}).get("3h", 0),
                        "wind_speed": item["wind"]["speed"],
                        "clouds": item["clouds"]["all"]
                    }
                    for item in forecast_data.get("list", [])
                ]
            }
            
            return weather_info
        
        except Exception as e:
            logger.error(f"Error fetching weather data: {e}")
            return None
    
    def estimate_soil_moisture(self, weather_data: Dict,
                              soil_type: str = "loam") -> float:
        """
        Estimate soil moisture from weather data
        
        Args:
            weather_data: Weather data dictionary
            soil_type: Type of soil (affects retention)
            
        Returns:
            Estimated soil moisture (0-1)
        """
        if not weather_data:
            return 0.5  # Default moderate moisture
        
        current = weather_data.get("current", {})
        precipitation = current.get("precipitation", 0)
        humidity = current.get("humidity", 50)
        temperature = current.get("temperature", 20)
        
        # Simple estimation model
        # Higher precipitation and humidity = higher moisture
        # Higher temperature = lower moisture (evaporation)
        
        precipitation_factor = min(precipitation / 10.0, 1.0)  # Normalize
        humidity_factor = humidity / 100.0
        temperature_factor = 1.0 - (min(temperature, 40) / 40.0) * 0.3
        
        moisture = (precipitation_factor * 0.4 + humidity_factor * 0.3 + 
                   temperature_factor * 0.3)
        
        # Soil type adjustments
        soil_factors = {
            "clay": 1.1,  # Retains more water
            "loam": 1.0,
            "sandy": 0.9  # Drains faster
        }
        moisture *= soil_factors.get(soil_type, 1.0)
        
        # Clip to valid range
        moisture = max(0.0, min(1.0, moisture))
        
        return moisture
    
    def assess_drought_risk(self, weather_data: Dict,
                           soil_moisture: float) -> Dict:
        """
        Assess drought risk based on weather and soil moisture
        
        Args:
            weather_data: Weather data dictionary
            soil_moisture: Current soil moisture (0-1)
            
        Returns:
            Dictionary with drought assessment
        """
        if not weather_data:
            return {
                "risk_level": "unknown",
                "score": 0.5,
                "factors": []
            }
        
        current = weather_data.get("current", {})
        forecast = weather_data.get("forecast", [])
        
        factors = []
        risk_score = 0.0
        
        # Low soil moisture
        if soil_moisture < 0.3:
            factors.append("Low soil moisture")
            risk_score += 0.4
        
        # Low precipitation
        precipitation = sum(item.get("precipitation", 0) for item in forecast[:3])
        if precipitation < 5:
            factors.append("Low forecasted precipitation")
            risk_score += 0.3
        
        # High temperature
        temperature = current.get("temperature", 20)
        if temperature > 30:
            factors.append("High temperature (increased evaporation)")
            risk_score += 0.2
        
        # Low humidity
        humidity = current.get("humidity", 50)
        if humidity < 40:
            factors.append("Low humidity")
            risk_score += 0.1
        
        # Determine risk level
        if risk_score >= 0.7:
            risk_level = "high"
        elif risk_score >= 0.4:
            risk_level = "moderate"
        else:
            risk_level = "low"
        
        return {
            "risk_level": risk_level,
            "score": risk_score,
            "factors": factors,
            "soil_moisture": soil_moisture,
            "recommendation": self._get_drought_recommendation(risk_level, soil_moisture)
        }
    
    def _get_drought_recommendation(self, risk_level: str, 
                                   soil_moisture: float) -> str:
        """Get recommendation based on drought risk"""
        if risk_level == "high":
            return "Immediate irrigation recommended. Consider water conservation measures."
        elif risk_level == "moderate":
            return "Monitor closely. Consider supplemental irrigation if dry conditions persist."
        else:
            return "Conditions are favorable. Maintain normal irrigation schedule."
    
    async def get_field_weather_summary(self, latitude: float, longitude: float) -> Dict:
        """
        Get comprehensive weather summary for a field
        
        Args:
            latitude: Field latitude
            longitude: Field longitude
            
        Returns:
            Dictionary with weather summary
        """
        weather_data = await self.get_weather_data(latitude, longitude)
        soil_moisture = self.estimate_soil_moisture(weather_data)
        drought_assessment = self.assess_drought_risk(weather_data, soil_moisture)
        
        return {
            "weather": weather_data,
            "soil_moisture": soil_moisture,
            "drought_assessment": drought_assessment,
            "processed_at": datetime.now().isoformat()
        }

