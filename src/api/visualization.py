"""
Map Visualization Endpoints
Provides interactive map views of crop data
"""
from fastapi import APIRouter, Query, HTTPException, Depends
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List, Optional
import json
from ..models.database import get_db, CropDetection, CropHealth

router = APIRouter()


@router.get("/map-view", response_class=HTMLResponse)
async def map_view(
    min_lat: Optional[float] = Query(None, description="Minimum latitude"),
    max_lat: Optional[float] = Query(None, description="Maximum latitude"),
    min_lon: Optional[float] = Query(None, description="Minimum longitude"),
    max_lon: Optional[float] = Query(None, description="Maximum longitude"),
    db: Session = Depends(get_db)
):
    """
    Interactive map view showing crop detections and health
    
    Shows fields on an interactive map with:
    - Crop type markers
    - Health status colors
    - Clickable field information
    """
    # Get detections for the area (or all if no bounds)
    query = db.query(CropDetection)
    if min_lat and max_lat and min_lon and max_lon:
        query = query.filter(
            CropDetection.latitude >= min_lat,
            CropDetection.latitude <= max_lat,
            CropDetection.longitude >= min_lon,
            CropDetection.longitude <= max_lon
        )
    
    detections = query.limit(100).all()  # Limit for performance
    
    # Get health data for these fields
    health_data = {}
    for detection in detections:
        health = db.query(CropHealth).filter(
            CropHealth.field_id == detection.field_id
        ).first()
        if health:
            health_data[detection.field_id] = health
    
    # Build map markers
    markers = []
    for detection in detections:
        health = health_data.get(detection.field_id)
        health_status = health.health_status if health else "unknown"
        
        # Color coding
        color_map = {
            "healthy": "#28a745",  # Green
            "moderate": "#ffc107",  # Yellow
            "stressed": "#dc3545",  # Red
            "unknown": "#6c757d"    # Gray
        }
        color = color_map.get(health_status, "#6c757d")
        
        # Popup content
        popup = f"""
        <b>{detection.crop_type.title()}</b><br>
        Confidence: {detection.confidence:.0%}<br>
        Health: {health_status}<br>
        Field ID: {detection.field_id}
        """
        
        markers.append({
            "lat": detection.latitude,
            "lon": detection.longitude,
            "color": color,
            "popup": popup,
            "crop": detection.crop_type,
            "confidence": detection.confidence
        })
    
    # Default center (Nairobi) if no bounds
    center_lat = (min_lat + max_lat) / 2 if min_lat and max_lat else -1.286389
    center_lon = (min_lon + max_lon) / 2 if min_lon and max_lon else 36.817223
    
    # Generate HTML with Leaflet.js map
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>CROPSENSUS - Crop Map View</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <style>
            body {{
                margin: 0;
                padding: 0;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            }}
            #map {{
                height: 100vh;
                width: 100%;
            }}
            .legend {{
                position: absolute;
                bottom: 30px;
                right: 10px;
                background: white;
                padding: 15px;
                border-radius: 5px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.3);
                z-index: 1000;
            }}
            .legend h3 {{
                margin: 0 0 10px 0;
                font-size: 14px;
            }}
            .legend-item {{
                display: flex;
                align-items: center;
                margin: 5px 0;
            }}
            .legend-color {{
                width: 20px;
                height: 20px;
                margin-right: 10px;
                border-radius: 3px;
            }}
            .info {{
                position: absolute;
                top: 10px;
                left: 10px;
                background: white;
                padding: 15px;
                border-radius: 5px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.3);
                z-index: 1000;
                max-width: 300px;
            }}
        </style>
    </head>
    <body>
        <div id="map"></div>
        <div class="info">
            <h3>🌾 CROPSENSUS Map</h3>
            <p><strong>Total Fields:</strong> {len(markers)}</p>
            <p>Click on markers for details</p>
        </div>
        <div class="legend">
            <h3>Health Status</h3>
            <div class="legend-item">
                <div class="legend-color" style="background: #28a745;"></div>
                <span>Healthy</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #ffc107;"></div>
                <span>Moderate</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #dc3545;"></div>
                <span>Stressed</span>
            </div>
            <div class="legend-item">
                <div class="legend-color" style="background: #6c757d;"></div>
                <span>Unknown</span>
            </div>
        </div>
        
        <script>
            // Initialize map
            var map = L.map('map').setView([{center_lat}, {center_lon}], 10);
            
            // Add tile layer
            L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
                attribution: '© OpenStreetMap contributors'
            }}).addTo(map);
            
            // Add markers
            var markers = {markers};
            
            markers.forEach(function(marker) {{
                var circle = L.circleMarker([marker.lat, marker.lon], {{
                    radius: 10,
                    fillColor: marker.color,
                    color: '#fff',
                    weight: 2,
                    opacity: 1,
                    fillOpacity: 0.7
                }}).addTo(map);
                
                circle.bindPopup(marker.popup);
            }});
            
            // Fit bounds if markers exist
            if (markers.length > 0) {{
                var group = new L.featureGroup(markers.map(m => 
                    L.marker([m.lat, m.lon])
                ));
                map.fitBounds(group.getBounds().pad(0.1));
            }}
        </script>
    </body>
    </html>
    """
    
    # Convert markers to JSON
    markers_json = json.dumps(markers)
    html_content = html_content.replace("{markers}", markers_json)
    
    return html_content


@router.get("/health-heatmap", response_class=HTMLResponse)
async def health_heatmap(
    min_lat: Optional[float] = Query(None),
    max_lat: Optional[float] = Query(None),
    min_lon: Optional[float] = Query(None),
    max_lon: Optional[float] = Query(None),
    db: Session = Depends(get_db)
):
    """
    Health heatmap showing crop health across a region
    
    Visualizes NDVI values as a heatmap overlay
    """
    query = db.query(CropHealth)
    if min_lat and max_lat and min_lon and max_lon:
        query = query.filter(
            CropHealth.latitude >= min_lat,
            CropHealth.latitude <= max_lat,
            CropHealth.longitude >= min_lon,
            CropHealth.longitude <= max_lon
        )
    
    health_records = query.limit(100).all()
    
    # Similar implementation to map_view but with heatmap visualization
    # This is a simplified version - full heatmap requires additional libraries
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>CROPSENSUS - Health Heatmap</title>
        <meta charset="utf-8">
        <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
        <script src="https://unpkg.com/leaflet.heat@0.2.0/dist/leaflet-heat.js"></script>
        <style>
            body {{ margin: 0; padding: 0; }}
            #map {{ height: 100vh; width: 100%; }}
        </style>
    </head>
    <body>
        <div id="map"></div>
        <script>
            var map = L.map('map').setView([-1.286389, 36.817223], 10);
            L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png').addTo(map);
            
            // Health data points (would be populated from database)
            var points = {json.dumps([
                [h.latitude, h.longitude, h.ndvi_mean or 0.5]
                for h in health_records
            ])};
            
            var heat = L.heatLayer(points, {{
                radius: 25,
                blur: 15,
                maxZoom: 17,
                gradient: {{
                    0.0: 'red',
                    0.3: 'yellow',
                    0.6: 'green'
                }}
            }}).addTo(map);
        </script>
    </body>
    </html>
    """
    
    import json
    return html_content

