"""
Farmer Web Interface
HTML pages for farmers to view their land
"""
from fastapi import APIRouter, Query, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import Optional
import json

from ..models.database import get_db, Field, CropDetection, CropHealth
from ..models.land_registry import KenyaLandRegistry

router = APIRouter()


@router.get("/my-land/{title_deed_number}/view", response_class=HTMLResponse)
async def farmer_land_view(
    title_deed_number: str,
    db: Session = Depends(get_db)
):
    """
    Beautiful web page for farmer to view their land
    
    Shows:
    - Satellite imagery of the land
    - Current crop detection
    - Health status with NDVI visualization
    - Recent updates
    - Weather information
    """
    try:
        # Get field
        field = db.query(Field).filter(
            Field.title_deed_number == title_deed_number
        ).first()
        
        if not field:
            raise HTTPException(status_code=404, detail="Land not registered")
        
        # Get latest data
        latest_detection = db.query(CropDetection).filter(
            CropDetection.field_id == field.field_id
        ).order_by(CropDetection.created_at.desc()).first()
        
        latest_health = db.query(CropHealth).filter(
            CropHealth.field_id == field.field_id
        ).order_by(CropHealth.created_at.desc()).first()
        
        # Prepare data
        crop_type = latest_detection.crop_type if latest_detection else "Unknown"
        crop_confidence = latest_detection.confidence if latest_detection else 0.0
        health_status = latest_health.health_status if latest_health else "Unknown"
        ndvi_mean = latest_health.ndvi_mean if latest_health else None
        healthy_pct = latest_health.healthy_percentage if latest_health else 0.0
        
        # Health status colors
        health_colors = {
            "healthy": "#28a745",
            "moderate": "#ffc107",
            "stressed": "#dc3545",
            "unknown": "#6c757d"
        }
        health_color = health_colors.get(health_status, "#6c757d")
        
        html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <title>My Land - {title_deed_number} | CROPSENSUS</title>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
            <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
            <style>
                * {{
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }}
                :root {{
                    --primary: #667eea;
                    --secondary: #764ba2;
                    --success: #48bb78;
                    --warning: #ed8936;
                    --danger: #f56565;
                    --dark: #2d3748;
                    --gray: #718096;
                    --light: #f7fafc;
                    --white: #ffffff;
                    --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    --shadow-md: 0 4px 6px rgba(0,0,0,0.1);
                    --shadow-lg: 0 10px 25px rgba(0,0,0,0.15);
                }}
                body {{
                    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                    background: var(--light);
                    color: var(--dark);
                    line-height: 1.6;
                }}
                .navbar {{
                    background: var(--white);
                    padding: 1rem 2rem;
                    box-shadow: var(--shadow-md);
                    position: sticky;
                    top: 0;
                    z-index: 1000;
                }}
                .nav-container {{
                    max-width: 1400px;
                    margin: 0 auto;
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                }}
                .logo {{
                    font-size: 1.5rem;
                    font-weight: 800;
                    background: var(--gradient-primary);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    text-decoration: none;
                }}
                .header {{
                    background: var(--gradient-primary);
                    color: white;
                    padding: 4rem 2rem;
                    text-align: center;
                    position: relative;
                    overflow: hidden;
                }}
                .header::before {{
                    content: '';
                    position: absolute;
                    top: -50%;
                    right: -50%;
                    width: 200%;
                    height: 200%;
                    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
                }}
                .header-content {{
                    position: relative;
                    z-index: 1;
                }}
                .header h1 {{
                    margin-bottom: 0.5rem;
                    font-size: clamp(2rem, 4vw, 3rem);
                    font-weight: 800;
                }}
                .container {{
                    max-width: 1400px;
                    margin: 0 auto;
                    padding: 2rem;
                }}
                .stats-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                    gap: 1.5rem;
                    margin-bottom: 2rem;
                }}
                .stat-card {{
                    background: var(--white);
                    padding: 2rem;
                    border-radius: 20px;
                    box-shadow: var(--shadow-md);
                    transition: transform 0.3s, box-shadow 0.3s;
                    border: 2px solid transparent;
                }}
                .stat-card:hover {{
                    transform: translateY(-5px);
                    box-shadow: var(--shadow-lg);
                    border-color: var(--primary);
                }}
                .stat-card h3 {{
                    color: var(--gray);
                    font-size: 0.95rem;
                    margin-bottom: 0.75rem;
                    text-transform: uppercase;
                    letter-spacing: 0.5px;
                    font-weight: 600;
                }}
                .stat-card .value {{
                    font-size: 2.5rem;
                    font-weight: 800;
                    color: var(--dark);
                    background: var(--gradient-primary);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    background-clip: text;
                }}
                .stat-card small {{
                    color: var(--gray);
                    font-size: 0.9rem;
                    display: block;
                    margin-top: 0.5rem;
                }}
                .map-container {{
                    background: var(--white);
                    border-radius: 20px;
                    padding: 1.5rem;
                    box-shadow: var(--shadow-md);
                    margin-bottom: 2rem;
                }}
                .map-container h2 {{
                    margin-bottom: 1.5rem;
                    color: var(--dark);
                    font-weight: 700;
                    font-size: 1.5rem;
                }}
                #map {{
                    height: 450px;
                    width: 100%;
                    border-radius: 15px;
                    box-shadow: var(--shadow-sm);
                }}
                .health-indicator {{
                    display: inline-block;
                    width: 24px;
                    height: 24px;
                    border-radius: 50%;
                    margin-right: 10px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.2);
                    vertical-align: middle;
                }}
                .update-card {{
                    background: var(--white);
                    padding: 1.75rem;
                    border-radius: 15px;
                    box-shadow: var(--shadow-md);
                    margin-bottom: 1rem;
                    transition: transform 0.3s;
                }}
                .update-card:hover {{
                    transform: translateX(5px);
                }}
                .info-section {{
                    background: var(--white);
                    padding: 2rem;
                    border-radius: 20px;
                    box-shadow: var(--shadow-md);
                    margin-bottom: 1.5rem;
                    border-left: 4px solid var(--primary);
                }}
                .info-section h2 {{
                    margin-bottom: 1.5rem;
                    color: var(--dark);
                    font-weight: 700;
                    font-size: 1.75rem;
                }}
                .info-section p {{
                    color: var(--dark);
                    line-height: 1.8;
                    margin-bottom: 0.75rem;
                }}
                .info-section strong {{
                    color: var(--primary);
                    font-weight: 600;
                }}
                .badge {{
                    display: inline-block;
                    padding: 0.4rem 1rem;
                    border-radius: 50px;
                    font-size: 0.9rem;
                    font-weight: 600;
                    box-shadow: var(--shadow-sm);
                }}
                .btn {{
                    display: inline-block;
                    padding: 0.875rem 2rem;
                    background: var(--gradient-primary);
                    color: white;
                    text-decoration: none;
                    border-radius: 50px;
                    font-weight: 600;
                    margin: 0.5rem;
                    transition: transform 0.3s, box-shadow 0.3s;
                    box-shadow: var(--shadow-md);
                }}
                .btn:hover {{
                    transform: translateY(-2px);
                    box-shadow: var(--shadow-lg);
                }}
                .btn-success {{
                    background: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
                }}
            </style>
    </head>
    <body>
            <nav class="navbar">
                <div class="nav-container">
                    <a href="/" class="logo">🌾 CROPSENSUS</a>
                    <div>
                        <a href="/" style="color: var(--gray); text-decoration: none; margin-right: 1rem;">← Back Home</a>
                    </div>
                </div>
            </nav>
            <div class="header">
                <div class="header-content">
                    <h1>🌾 My Land Dashboard</h1>
                    <p style="font-size: 1.2rem; margin-top: 0.5rem; opacity: 0.95;">Title Deed: {title_deed_number}</p>
                    <p style="font-size: 1.1rem; margin-top: 0.5rem; opacity: 0.9;">{field.farmer_name or 'Farmer'}'s Field</p>
                </div>
            </div>
            
            <div class="container">
                <div class="stats-grid">
                    <div class="stat-card">
                        <h3>Current Crop</h3>
                        <div class="value">{crop_type.title()}</div>
                        <small>Confidence: {crop_confidence:.0%}</small>
                    </div>
                    <div class="stat-card">
                        <h3>Health Status</h3>
                        <div class="value">
                            <span class="health-indicator" style="background: {health_color};"></span>
                            {health_status.title()}
                        </div>
                        {f'<small>Healthy: {healthy_pct:.1f}%</small>' if ndvi_mean else ''}
                    </div>
                    <div class="stat-card">
                        <h3>Location</h3>
                        <div class="value">{field.county or 'Unknown'}</div>
                        <small>{field.village or ''}</small>
                    </div>
                    <div class="stat-card">
                        <h3>Area</h3>
                        <div class="value">{field.area_hectares or 'N/A'} ha</div>
                        <small>Title Deed Registered</small>
                    </div>
                </div>
                
                <div class="map-container">
                    <h2>🗺️ Your Land Map with Sentinel Imagery</h2>
                    <p style="color: var(--gray); margin-bottom: 1rem; font-size: 0.95rem;">
                        Interactive map showing your field with satellite imagery overlay and crop health zones
                    </p>
                    <div id="map"></div>
                    <div style="margin-top: 1rem; padding: 1rem; background: var(--light); border-radius: 10px;">
                        <h3 style="font-size: 1.1rem; margin-bottom: 0.75rem;">📍 Map Features:</h3>
                        <ul style="list-style: none; padding: 0; line-height: 1.8;">
                            <li>🛰️ <strong>Sentinel-2 Satellite Imagery</strong> - Switch to "Satellite View" layer</li>
                            <li>🟢 <strong>Healthy Zones</strong> - Optimal crop growth areas</li>
                            <li>🟡 <strong>Moderate Zones</strong> - Areas needing attention</li>
                            <li>🔴 <strong>Stressed Zones</strong> - Areas requiring immediate action</li>
                            <li>📍 <strong>Field Boundary</strong> - Your registered land area</li>
                        </ul>
                    </div>
                </div>
                
                {f'''
                <div class="info-section">
                    <h2>📍 Farm Zones & Areas</h2>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin-top: 1rem;">
                        <div style="padding: 1rem; background: #d4edda; border-radius: 10px; border-left: 4px solid #28a745;">
                            <div style="font-weight: 700; color: #155724; margin-bottom: 0.5rem;">🟢 Healthy Zone</div>
                            <div style="font-size: 1.5rem; font-weight: 800; color: #28a745;">{latest_health.healthy_percentage or 0:.1f}%</div>
                            <small style="color: #155724;">Optimal growth, NDVI > 0.6</small>
                        </div>
                        <div style="padding: 1rem; background: #fff3cd; border-radius: 10px; border-left: 4px solid #ffc107;">
                            <div style="font-weight: 700; color: #856404; margin-bottom: 0.5rem;">🟡 Moderate Zone</div>
                            <div style="font-size: 1.5rem; font-weight: 800; color: #ffc107;">{latest_health.moderate_percentage or 0:.1f}%</div>
                            <small style="color: #856404;">Adequate growth, NDVI: 0.3-0.6</small>
                        </div>
                        <div style="padding: 1rem; background: #f8d7da; border-radius: 10px; border-left: 4px solid #dc3545;">
                            <div style="font-weight: 700; color: #721c24; margin-bottom: 0.5rem;">🔴 Stressed Zone</div>
                            <div style="font-size: 1.5rem; font-weight: 800; color: #dc3545;">{latest_health.stressed_percentage or 0:.1f}%</div>
                            <small style="color: #721c24;">Needs attention, NDVI < 0.3</small>
                        </div>
                    </div>
                    <p style="margin-top: 1rem; color: var(--gray);">
                        These zones are calculated from NDVI analysis of Sentinel-2 satellite imagery. 
                        Healthy zones show optimal crop growth, while stressed zones may indicate drought, disease, or nutrient deficiency.
                    </p>
                </div>
                ''' if latest_health else ''}
                
                <div class="info-section">
                    <h2>📊 Latest Detection</h2>
                    {f'''
                    <p><strong>Crop Type:</strong> {latest_detection.crop_type.title()}</p>
                    <p><strong>Confidence:</strong> {latest_detection.confidence:.0%}</p>
                    <p><strong>Detected:</strong> {latest_detection.created_at.strftime("%Y-%m-%d %H:%M") if latest_detection else 'Never'}</p>
                    ''' if latest_detection else '<p>No crop detection available yet. Run an update to detect crops.</p>'}
                </div>
                
                <div class="info-section">
                    <h2>🏥 Health Assessment</h2>
                    {f'''
                    <p><strong>Status:</strong> <span class="badge" style="background: {health_color}; color: white;">{health_status.title()}</span></p>
                    <p><strong>NDVI Mean:</strong> {ndvi_mean:.3f}</p>
                    <p><strong>Healthy Area:</strong> {healthy_pct:.1f}%</p>
                    <p><strong>Last Assessment:</strong> {latest_health.created_at.strftime("%Y-%m-%d %H:%M") if latest_health else 'Never'}</p>
                    ''' if latest_health else '<p>No health assessment available yet. Run an update to assess health.</p>'}
                </div>
                
                <div class="info-section">
                    <h2>📝 Actions</h2>
                    <p>
                        <a href="/api/v1/farmer/my-land/{title_deed_number}/update" class="btn">
                            🔄 Update Land Info
                        </a>
                        <a href="/api/v1/farmer/my-land/{title_deed_number}" class="btn btn-success">
                            📊 View Detailed Data (JSON)
                        </a>
                    </p>
                </div>
            </div>
            
            <script>
                // Initialize map centered on field
                var map = L.map('map').setView([{field.latitude}, {field.longitude}], 15);
                
                // Add base tile layer
                var osmLayer = L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
                    attribution: '© OpenStreetMap contributors',
                    maxZoom: 19
                }}).addTo(map);
                
                // Add Sentinel-2 satellite imagery layer (if available)
                var sentinelLayer = L.tileLayer('https://tile.mierune.co.jp/mierune_mono/{z}/{x}/{y}.png', {{
                    attribution: '© Sentinel-2, Mierune',
                    maxZoom: 18,
                    opacity: 0.7
                }});
                
                // Layer control
                var baseMaps = {{
                    "OpenStreetMap": osmLayer,
                    "Satellite View": sentinelLayer
                }};
                L.control.layers(baseMaps).addTo(map);
                
                // Calculate field boundary (approximate based on area)
                var areaHectares = {field.area_hectares or 1};
                var radiusMeters = Math.sqrt(areaHectares * 10000 / Math.PI); // Convert hectares to square meters, then to radius
                var radiusLat = radiusMeters / 111000; // Approximate meters per degree latitude
                
                // Add field boundary circle
                var fieldCircle = L.circle([{field.latitude}, {field.longitude}], {{
                    radius: radiusMeters,
                    color: '#667eea',
                    fillColor: '#667eea',
                    fillOpacity: 0.2,
                    weight: 2
                }}).addTo(map);
                
                // Add marker for field center
                var marker = L.marker([{field.latitude}, {field.longitude}], {{
                    icon: L.icon({{
                        iconUrl: 'https://raw.githubusercontent.com/pointhi/leaflet-color-markers/master/img/marker-icon-green.png',
                        shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
                        iconSize: [25, 41],
                        iconAnchor: [12, 41],
                        popupAnchor: [1, -34],
                        shadowSize: [41, 41]
                    }})
                }}).addTo(map);
                
                marker.bindPopup(`
                    <div style="text-align: center;">
                        <b>🌾 {title_deed_number}</b><br>
                        <strong>{field.farmer_name or 'Field'}</strong><br>
                        📍 {field.county or 'Kenya'}<br>
                        📏 Area: {field.area_hectares or 'N/A'} hectares<br>
                        <small>Click outside map for zone details</small>
                    </div>
                `);
                
                // Add zone information if available
                {f'''
                // Health zones from latest assessment
                var healthyPct = {latest_health.healthy_percentage or 0};
                var moderatePct = {latest_health.moderate_percentage or 0};
                var stressedPct = {latest_health.stressed_percentage or 0};
                
                // Add zone circles (simplified visualization)
                if (healthyPct > 0) {{
                    var healthyCircle = L.circle([{field.latitude}, {field.longitude}], {{
                        radius: radiusMeters * Math.sqrt(healthyPct / 100),
                        color: '#28a745',
                        fillColor: '#28a745',
                        fillOpacity: 0.15,
                        weight: 2
                    }}).addTo(map);
                    healthyCircle.bindPopup('🟢 Healthy Zone: ' + healthyPct.toFixed(1) + '%<br>NDVI > 0.6');
                }}
                
                if (moderatePct > 0) {{
                    var moderateCircle = L.circle([{field.latitude}, {field.longitude}], {{
                        radius: radiusMeters * Math.sqrt((healthyPct + moderatePct) / 100),
                        color: '#ffc107',
                        fillColor: '#ffc107',
                        fillOpacity: 0.15,
                        weight: 2
                    }}).addTo(map);
                    moderateCircle.bindPopup('🟡 Moderate Zone: ' + moderatePct.toFixed(1) + '%<br>NDVI: 0.3-0.6');
                }}
                
                if (stressedPct > 0) {{
                    var stressedCircle = L.circle([{field.latitude}, {field.longitude}], {{
                        radius: radiusMeters,
                        color: '#dc3545',
                        fillColor: '#dc3545',
                        fillOpacity: 0.15,
                        weight: 2
                    }}).addTo(map);
                    stressedCircle.bindPopup('🔴 Stressed Zone: ' + stressedPct.toFixed(1) + '%<br>NDVI < 0.3');
                }}
                ''' if latest_health else ''}
                
                // Add info box
                var info = L.control({{position: 'bottomright'}});
                info.onAdd = function(map) {{
                    var div = L.DomUtil.create('div', 'info');
                    div.innerHTML = `
                        <h4 style="margin: 0 0 10px 0;">🗺️ Farm Map</h4>
                        <div style="font-size: 0.9rem;">
                            <div style="margin-bottom: 5px;">
                                <span style="display: inline-block; width: 12px; height: 12px; background: #28a745; border-radius: 50%; margin-right: 5px;"></span>
                                Healthy Zone
                            </div>
                            <div style="margin-bottom: 5px;">
                                <span style="display: inline-block; width: 12px; height: 12px; background: #ffc107; border-radius: 50%; margin-right: 5px;"></span>
                                Moderate Zone
                            </div>
                            <div style="margin-bottom: 5px;">
                                <span style="display: inline-block; width: 12px; height: 12px; background: #dc3545; border-radius: 50%; margin-right: 5px;"></span>
                                Stressed Zone
                            </div>
                            <hr style="margin: 10px 0;">
                            <small>🛰️ Switch layers for<br>Sentinel-2 imagery</small>
                        </div>
                    `;
                    return div;
                }};
                info.addTo(map);
            </script>
        </body>
        </html>
        """
        
        return html_content
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading land view: {str(e)}")

