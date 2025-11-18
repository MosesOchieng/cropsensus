"""
Web Pages for CROPSENSUS
Separate pages for different user types
"""
from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def landing_page():
    """
    Main landing page for CROPSENSUS
    Marketing/home page for farmers, agribusinesses, and governments
    """
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title>CROPSENSUS - The Intelligent Crop Awareness System for Africa</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <meta name="description" content="Satellite-powered, AI-driven crop monitoring system for Africa. Identify crops, monitor health, and get actionable insights.">
        <link rel="preconnect" href="https://fonts.googleapis.com">
        <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            :root {
                --primary: #667eea;
                --primary-dark: #5568d3;
                --secondary: #764ba2;
                --accent: #f093fb;
                --success: #48bb78;
                --warning: #ed8936;
                --danger: #f56565;
                --dark: #2d3748;
                --gray: #718096;
                --light: #f7fafc;
                --white: #ffffff;
                --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                --gradient-success: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
                --shadow-sm: 0 2px 4px rgba(0,0,0,0.1);
                --shadow-md: 0 4px 6px rgba(0,0,0,0.1);
                --shadow-lg: 0 10px 25px rgba(0,0,0,0.15);
                --shadow-xl: 0 20px 40px rgba(0,0,0,0.2);
            }
            body {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                line-height: 1.6;
                color: var(--dark);
                background: var(--white);
                overflow-x: hidden;
            }
            /* Navbar */
            .navbar {
                background: var(--white);
                padding: 1.25rem 2rem;
                box-shadow: var(--shadow-sm);
                position: sticky;
                top: 0;
                z-index: 1000;
                backdrop-filter: blur(10px);
                background: rgba(255, 255, 255, 0.95);
            }
            .nav-container {
                max-width: 1400px;
                margin: 0 auto;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }
            .logo {
                font-size: 1.75rem;
                font-weight: 800;
                background: var(--gradient-primary);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            }
            .nav-links {
                display: flex;
                gap: 2.5rem;
                list-style: none;
                align-items: center;
            }
            .nav-links a {
                text-decoration: none;
                color: var(--dark);
                font-weight: 500;
                font-size: 0.95rem;
                transition: color 0.3s ease;
                position: relative;
            }
            .nav-links a::after {
                content: '';
                position: absolute;
                bottom: -5px;
                left: 0;
                width: 0;
                height: 2px;
                background: var(--primary);
                transition: width 0.3s ease;
            }
            .nav-links a:hover {
                color: var(--primary);
            }
            .nav-links a:hover::after {
                width: 100%;
            }
            .nav-cta {
                background: var(--gradient-primary);
                color: white !important;
                padding: 0.6rem 1.5rem;
                border-radius: 50px;
                font-weight: 600;
                transition: transform 0.3s, box-shadow 0.3s;
            }
            .nav-cta::after {
                display: none;
            }
            .nav-cta:hover {
                transform: translateY(-2px);
                box-shadow: var(--shadow-md);
            }
            /* Hero Section */
            .hero {
                background: var(--gradient-primary);
                color: white;
                padding: 8rem 2rem 6rem;
                text-align: center;
                position: relative;
                overflow: hidden;
            }
            .hero::before {
                content: '';
                position: absolute;
                top: -50%;
                right: -50%;
                width: 200%;
                height: 200%;
                background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
                animation: pulse 20s infinite;
            }
            @keyframes pulse {
                0%, 100% { transform: scale(1); opacity: 0.5; }
                50% { transform: scale(1.1); opacity: 0.7; }
            }
            .hero-content {
                max-width: 900px;
                margin: 0 auto;
                position: relative;
                z-index: 1;
            }
            .hero h1 {
                font-size: clamp(2.5rem, 6vw, 4.5rem);
                margin-bottom: 1.5rem;
                font-weight: 800;
                line-height: 1.1;
                text-shadow: 0 2px 10px rgba(0,0,0,0.2);
            }
            .hero .subtitle {
                font-size: clamp(1.1rem, 2vw, 1.5rem);
                margin-bottom: 2.5rem;
                opacity: 0.95;
                font-weight: 400;
                line-height: 1.6;
            }
            .hero .description {
                font-size: 1.1rem;
                margin-bottom: 3rem;
                opacity: 0.9;
                max-width: 700px;
                margin-left: auto;
                margin-right: auto;
            }
            .cta-buttons {
                display: flex;
                gap: 1.25rem;
                justify-content: center;
                flex-wrap: wrap;
                margin-top: 2rem;
            }
            .btn {
                padding: 1.1rem 2.5rem;
                border-radius: 50px;
                text-decoration: none;
                font-weight: 600;
                font-size: 1.05rem;
                transition: all 0.3s ease;
                display: inline-flex;
                align-items: center;
                gap: 0.5rem;
                box-shadow: var(--shadow-md);
            }
            .btn-primary {
                background: white;
                color: var(--primary);
            }
            .btn-primary:hover {
                transform: translateY(-3px);
                box-shadow: var(--shadow-lg);
            }
            .btn-secondary {
                background: rgba(255,255,255,0.2);
                color: white;
                border: 2px solid white;
                backdrop-filter: blur(10px);
            }
            .btn-secondary:hover {
                background: white;
                color: var(--primary);
                transform: translateY(-3px);
            }
            /* Stats Section */
            .stats {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 2rem;
                padding: 4rem 2rem;
                background: var(--light);
                max-width: 1400px;
                margin: 0 auto;
            }
            .stat-item {
                text-align: center;
                padding: 1.5rem;
            }
            .stat-icon {
                font-size: 3.5rem;
                margin-bottom: 1rem;
                display: block;
            }
            .stat-label {
                color: var(--gray);
                font-size: 0.95rem;
                font-weight: 500;
                text-transform: uppercase;
                letter-spacing: 0.5px;
                margin-top: 0.5rem;
            }
            /* Features Section */
            .features {
                padding: 6rem 2rem;
                max-width: 1400px;
                margin: 0 auto;
            }
            .section-header {
                text-align: center;
                margin-bottom: 4rem;
            }
            .section-header h2 {
                font-size: clamp(2rem, 4vw, 3rem);
                margin-bottom: 1rem;
                color: var(--dark);
                font-weight: 800;
            }
            .section-header p {
                font-size: 1.2rem;
                color: var(--gray);
                max-width: 600px;
                margin: 0 auto;
            }
            .features-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
                gap: 2rem;
            }
            .feature-card {
                background: var(--white);
                padding: 2.5rem;
                border-radius: 20px;
                box-shadow: var(--shadow-sm);
                text-align: center;
                transition: all 0.3s ease;
                border: 2px solid transparent;
                position: relative;
                overflow: hidden;
            }
            .feature-card::before {
                content: '';
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 4px;
                background: var(--gradient-primary);
                transform: scaleX(0);
                transition: transform 0.3s ease;
            }
            .feature-card:hover {
                transform: translateY(-8px);
                box-shadow: var(--shadow-xl);
                border-color: var(--primary);
            }
            .feature-card:hover::before {
                transform: scaleX(1);
            }
            .feature-icon {
                font-size: 4rem;
                margin-bottom: 1.5rem;
                display: block;
                filter: drop-shadow(0 4px 6px rgba(0,0,0,0.1));
            }
            .feature-card h3 {
                font-size: 1.5rem;
                margin-bottom: 1rem;
                color: var(--dark);
                font-weight: 700;
            }
            .feature-card p {
                color: var(--gray);
                line-height: 1.7;
                font-size: 1rem;
            }
            /* Use Cases Section */
            .use-cases {
                background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
                padding: 6rem 2rem;
            }
            .use-cases-container {
                max-width: 1400px;
                margin: 0 auto;
            }
            .use-cases-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 2rem;
            }
            .use-case {
                background: var(--white);
                padding: 2.5rem;
                border-radius: 20px;
                box-shadow: var(--shadow-md);
                border-left: 5px solid var(--primary);
                transition: all 0.3s ease;
            }
            .use-case:hover {
                transform: translateX(5px);
                box-shadow: var(--shadow-lg);
            }
            .use-case h3 {
                color: var(--primary);
                margin-bottom: 1.5rem;
                font-size: 1.5rem;
                font-weight: 700;
                display: flex;
                align-items: center;
                gap: 0.75rem;
            }
            .use-case ul {
                list-style: none;
                padding-left: 0;
            }
            .use-case li {
                padding: 0.75rem 0;
                color: var(--dark);
                font-size: 1rem;
                line-height: 1.6;
                display: flex;
                align-items: flex-start;
                gap: 0.75rem;
            }
            .use-case li::before {
                content: "✓";
                color: var(--success);
                font-weight: bold;
                font-size: 1.2rem;
                flex-shrink: 0;
                margin-top: 2px;
            }
            /* Footer */
            .footer {
                background: var(--dark);
                color: white;
                padding: 4rem 2rem 2rem;
                text-align: center;
            }
            .footer-container {
                max-width: 1400px;
                margin: 0 auto;
            }
            .footer-links {
                display: flex;
                justify-content: center;
                gap: 2.5rem;
                margin-bottom: 2rem;
                flex-wrap: wrap;
            }
            .footer-links a {
                color: rgba(255,255,255,0.8);
                text-decoration: none;
                font-weight: 500;
                transition: color 0.3s;
            }
            .footer-links a:hover {
                color: white;
            }
            .footer-text {
                margin-top: 2rem;
                opacity: 0.7;
                font-size: 0.95rem;
            }
            /* Responsive */
            @media (max-width: 768px) {
                .nav-links {
                    gap: 1.5rem;
                    font-size: 0.9rem;
                }
                .hero {
                    padding: 5rem 1.5rem 4rem;
                }
                .cta-buttons {
                    flex-direction: column;
                    align-items: stretch;
                }
                .btn {
                    justify-content: center;
                }
            }
        </style>
    </head>
    <body>
        <nav class="navbar">
            <div class="nav-container">
                <div class="logo">
                    <span>🌾</span> CROPSENSUS
                </div>
                <ul class="nav-links">
                    <li><a href="/">Home</a></li>
                    <li><a href="/for-farmers">For Farmers</a></li>
                    <li><a href="/api">API</a></li>
                    <li><a href="/docs">Documentation</a></li>
                    <li><a href="/for-farmers" class="nav-cta">Get Started</a></li>
                </ul>
            </div>
        </nav>

        <section class="hero">
            <div class="hero-content">
                <h1>🌾 CROPSENSUS</h1>
                <p class="subtitle">The Intelligent Crop Awareness System for Africa</p>
                <p class="description">
                    Satellite-powered, AI-driven platform with WhatsApp bot integration that automatically identifies crops, monitors health, 
                    and provides actionable insights to farmers through simple text messages. Access powerful crop monitoring tools 
                    directly from your phone - no app download required!
                </p>
                <div class="cta-buttons">
                    <a href="/for-farmers" class="btn btn-primary">
                        👨‍🌾 I'm a Farmer
                    </a>
                    <a href="/api" class="btn btn-secondary">
                        🔌 View API
                    </a>
                </div>
            </div>
        </section>

        <section class="stats">
            <div class="stat-item">
                <span class="stat-icon">🛰️</span>
                <div class="stat-label">Satellite-Powered</div>
                <p style="font-size: 0.9rem; color: var(--gray); margin-top: 0.5rem;">Real-time imagery from space</p>
            </div>
            <div class="stat-item">
                <span class="stat-icon">🤖</span>
                <div class="stat-label">AI-Driven</div>
                <p style="font-size: 0.9rem; color: var(--gray); margin-top: 0.5rem;">Machine learning crop detection</p>
            </div>
            <div class="stat-item">
                <span class="stat-icon">📍</span>
                <div class="stat-label">GPS-Linked</div>
                <p style="font-size: 0.9rem; color: var(--gray); margin-top: 0.5rem;">Precise field location</p>
            </div>
            <div class="stat-item">
                <span class="stat-icon">📱</span>
                <div class="stat-label">WhatsApp Bot</div>
                <p style="font-size: 0.9rem; color: var(--gray); margin-top: 0.5rem;">Access via simple text messages</p>
            </div>
        </section>

        <section class="features">
            <div class="section-header">
                <h2>Powerful Features</h2>
                <p>Everything you need to monitor and manage crops intelligently</p>
            </div>
            <div class="features-grid">
                <div class="feature-card">
                    <span class="feature-icon">🌾</span>
                    <h3>Automatic Crop Detection</h3>
                    <p>AI identifies what crops are growing in fields - maize, wheat, tea, sugarcane, and more - using advanced machine learning and satellite imagery analysis.</p>
                </div>
                <div class="feature-card">
                    <span class="feature-icon">🏥</span>
                    <h3>Health Monitoring</h3>
                    <p>Track crop health in real-time using NDVI, EVI, and weather data. Know when crops are stressed before it's too late with intelligent alerts.</p>
                </div>
                <div class="feature-card">
                    <span class="feature-icon">🗺️</span>
                    <h3>Regional Mapping</h3>
                    <p>Generate automated crop maps for counties, regions, or entire countries. See what's growing where at a glance with beautiful visualizations.</p>
                </div>
                <div class="feature-card">
                    <span class="feature-icon">📊</span>
                    <h3>Actionable Insights</h3>
                    <p>Get fertilizer advice, irrigation scheduling, pest alerts, and yield forecasts based on crop type and current field conditions.</p>
                </div>
                <div class="feature-card">
                    <span class="feature-icon">🌦️</span>
                    <h3>Drought Prediction</h3>
                    <p>Early warning system for drought and stress conditions. Combines satellite data, soil moisture, and weather forecasts for accurate predictions.</p>
                </div>
                <div class="feature-card">
                    <span class="feature-icon">📱</span>
                    <h3>WhatsApp Bot Integration</h3>
                    <p>Access everything through "Cropsensus" WhatsApp bot! Register land, view maps, check crop status, and get updates - all through simple text commands. No app download needed!</p>
                </div>
            </div>
        </section>

        <section class="how-it-works" style="padding: 6rem 2rem; background: var(--white);">
            <div style="max-width: 1200px; margin: 0 auto;">
                <div class="section-header">
                    <h2>How CROPSENSUS Works</h2>
                    <p>From registration to crop monitoring - all through your phone</p>
                </div>
                <div style="max-width: 900px; margin: 0 auto; text-align: left;">
                    <div style="background: var(--light); padding: 3rem; border-radius: 20px; line-height: 1.9; font-size: 1.1rem; color: var(--dark); box-shadow: var(--shadow-sm);">
                        <p style="margin-bottom: 1.5rem;">
                            <strong>CROPSENSUS</strong> is an intelligent crop monitoring system that combines <strong>satellite imagery, artificial intelligence, and a WhatsApp bot</strong> to help African farmers monitor their crops remotely through simple text messages.
                        </p>
                        <p style="margin-bottom: 1.5rem;">
                            The system works by first allowing farmers to <strong>register their land parcels using their title deed numbers through the WhatsApp bot called "Cropsensus"</strong>—farmers simply send a message like <code style="background: white; padding: 0.3rem 0.6rem; border-radius: 5px; font-size: 0.95rem;">*register LR209/75/1234 John Kipchoge john@email.com</code> to the bot, which automatically links their title deed to GPS coordinates through a land registry lookup and sends them a verification code via email.
                        </p>
                        <p style="margin-bottom: 1.5rem;">
                            Once registered and verified, the platform <strong>continuously monitors fields using Sentinel-2 satellite imagery</strong>, which provides high-resolution multispectral data that captures different wavelengths of light reflected by vegetation. This satellite data is processed through <strong>AI-powered crop classification models</strong> that identify what types of crops are growing in each field by analyzing their unique spectral signatures—essentially, each crop type reflects light differently, creating a distinctive "fingerprint" that machine learning algorithms can recognize with high accuracy.
                        </p>
                        <p style="margin-bottom: 1.5rem;">
                            The system then calculates <strong>vegetation indices like NDVI (Normalized Difference Vegetation Index) and EVI (Enhanced Vegetation Index)</strong> from the satellite imagery, which measure the health and density of crops by comparing how much near-infrared light (which healthy vegetation reflects strongly) versus red light (which it absorbs) is present in each pixel of the image. These indices are translated into <strong>visual health zones on an interactive map</strong>, where <span style="color: var(--success); font-weight: 600;">green areas</span> represent healthy crops with optimal growth, <span style="color: var(--warning); font-weight: 600;">yellow</span> indicates moderate conditions requiring attention, and <span style="color: var(--danger); font-weight: 600;">red</span> highlights stressed areas that may need immediate intervention due to drought, disease, or nutrient deficiencies.
                        </p>
                        <p style="margin-bottom: 1.5rem;">
                            The platform integrates <strong>weather data to assess soil moisture levels and predict drought risks</strong>, generating automated alerts when crops need attention. Farmers access this information primarily through the <strong>WhatsApp bot "Cropsensus" using simple text commands</strong>—they can send <code style="background: white; padding: 0.3rem 0.6rem; border-radius: 5px; font-size: 0.95rem;">*start</code> for an introduction, <code style="background: white; padding: 0.3rem 0.6rem; border-radius: 5px; font-size: 0.95rem;">*map LR209/75/1234</code> to view their land map with Sentinel imagery and health zones, <code style="background: white; padding: 0.3rem 0.6rem; border-radius: 5px; font-size: 0.95rem;">*status LR209/75/1234</code> to check current crop status, or <code style="background: white; padding: 0.3rem 0.6rem; border-radius: 5px; font-size: 0.95rem;">*update LR209/75/1234</code> to trigger a full analysis that fetches fresh satellite imagery, detects crops using AI, calculates health zones, and returns detailed results including crop type, health status, zone percentages, soil moisture, and drought risk.
                        </p>
                        <p style="margin-bottom: 0;">
                            The bot is <strong>fully integrated with all the core APIs</strong>, automatically processing satellite data, running AI models, calculating vegetation indices, and storing results in the database before sending formatted responses back to farmers via WhatsApp. Alternatively, farmers can access a <strong>web dashboard</strong> that displays detailed interactive maps with satellite imagery overlays, crop detection results, and zone-specific health information. The entire workflow—<strong>from WhatsApp message to satellite data acquisition to AI analysis to farmer notification—happens automatically</strong>, enabling farmers with basic smartphones and WhatsApp access to make data-driven decisions about irrigation, fertilization, and pest management without needing to download apps, learn complex interfaces, or physically inspect every corner of their fields, ultimately helping them increase yields and reduce losses through timely, science-based interventions delivered directly to their phones.
                        </p>
                    </div>
                </div>
                <div style="margin-top: 3rem; text-align: center;">
                    <h3 style="margin-bottom: 1.5rem; color: var(--dark); font-size: 1.5rem;">🚀 Quick Start with WhatsApp</h3>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; max-width: 1000px; margin: 0 auto;">
                        <div style="background: var(--gradient-primary); color: white; padding: 2rem; border-radius: 15px; box-shadow: var(--shadow-md);">
                            <div style="font-size: 2.5rem; margin-bottom: 1rem;">1️⃣</div>
                            <h4 style="margin-bottom: 0.5rem; font-size: 1.2rem;">Register</h4>
                            <p style="opacity: 0.9; font-size: 0.95rem;">Send <code style="background: rgba(255,255,255,0.2); padding: 0.2rem 0.5rem; border-radius: 5px;">*register [TITLE_DEED] [NAME] [EMAIL]</code> to register your land</p>
                        </div>
                        <div style="background: var(--gradient-primary); color: white; padding: 2rem; border-radius: 15px; box-shadow: var(--shadow-md);">
                            <div style="font-size: 2.5rem; margin-bottom: 1rem;">2️⃣</div>
                            <h4 style="margin-bottom: 0.5rem; font-size: 1.2rem;">Verify</h4>
                            <p style="opacity: 0.9; font-size: 0.95rem;">Check your email for verification code and send <code style="background: rgba(255,255,255,0.2); padding: 0.2rem 0.5rem; border-radius: 5px;">*verify [CODE]</code></p>
                        </div>
                        <div style="background: var(--gradient-primary); color: white; padding: 2rem; border-radius: 15px; box-shadow: var(--shadow-md);">
                            <div style="font-size: 2.5rem; margin-bottom: 1rem;">3️⃣</div>
                            <h4 style="margin-bottom: 0.5rem; font-size: 1.2rem;">Monitor</h4>
                            <p style="opacity: 0.9; font-size: 0.95rem;">Send <code style="background: rgba(255,255,255,0.2); padding: 0.2rem 0.5rem; border-radius: 5px;">*update [TITLE_DEED]</code> to get latest analysis</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <section class="use-cases">
            <div class="use-cases-container">
                <div class="section-header">
                    <h2>Who Uses CROPSENSUS</h2>
                    <p>Designed for everyone in the agricultural ecosystem</p>
                </div>
                <div class="use-cases-grid">
                    <div class="use-case">
                        <h3>👨‍🌾 Farmers</h3>
                        <ul>
                            <li>Register land via WhatsApp bot using title deed number</li>
                            <li>Receive verification code via email</li>
                            <li>View satellite images of your land with health zones</li>
                            <li>Monitor crop health automatically through WhatsApp</li>
                            <li>Get instant updates with <code>*update [TITLE_DEED]</code> command</li>
                            <li>Receive alerts for drought or stress via WhatsApp</li>
                            <li>Access detailed maps and insights through web dashboard</li>
                            <li>No app download required - works on any smartphone with WhatsApp!</li>
                        </ul>
                        <a href="/for-farmers" style="display: inline-block; margin-top: 1.5rem; color: var(--primary); font-weight: 600; text-decoration: none;">
                            Get Started → 
                        </a>
                    </div>
                    <div class="use-case">
                        <h3>🏢 Agribusinesses</h3>
                        <ul>
                            <li>Expected harvest volumes and timing</li>
                            <li>Field maturity tracking</li>
                            <li>Supply chain planning and optimization</li>
                            <li>Contract farming verification</li>
                            <li>Quality monitoring and assurance</li>
                            <li>Market intelligence and forecasting</li>
                        </ul>
                    </div>
                    <div class="use-case">
                        <h3>🏛️ Governments</h3>
                        <ul>
                            <li>Automated national crop mapping</li>
                            <li>Food security monitoring and planning</li>
                            <li>Subsidy program verification and fraud reduction</li>
                            <li>Drought early warning systems</li>
                            <li>Policy planning and implementation data</li>
                            <li>Emergency response coordination</li>
                        </ul>
                    </div>
                    <div class="use-case">
                        <h3>🏦 Insurers</h3>
                        <ul>
                            <li>Crop insurance verification and validation</li>
                            <li>Risk assessment and underwriting</li>
                            <li>Claims validation and processing</li>
                            <li>Yield loss documentation</li>
                            <li>Automated monitoring and reporting</li>
                            <li>Fraud detection and prevention</li>
                        </ul>
                    </div>
                </div>
            </div>
        </section>

        <footer class="footer">
            <div class="footer-container">
                <div class="footer-links">
                    <a href="/">Home</a>
                    <a href="/for-farmers">For Farmers</a>
                    <a href="/api">API</a>
                    <a href="/docs">Documentation</a>
                </div>
                <p class="footer-text">
                    &copy; 2024 CROPSENSUS - The Intelligent Crop Awareness System for Africa
                </p>
                <p class="footer-text" style="margin-top: 0.5rem;">
                    Satellite-powered, GPS-linked, AI crop sensing platform
                </p>
            </div>
        </footer>
    </body>
    </html>
    """
    return html_content


@router.get("/for-farmers", response_class=HTMLResponse)
async def for_farmers_page():
    """
    Landing page specifically for farmers
    Shows how to register and use CROPSENSUS
    """
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title>For Farmers - CROPSENSUS</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            :root {
                --primary: #667eea;
                --secondary: #764ba2;
                --success: #48bb78;
                --dark: #2d3748;
                --gray: #718096;
                --light: #f7fafc;
                --white: #ffffff;
                --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                --gradient-success: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
                --shadow-md: 0 4px 6px rgba(0,0,0,0.1);
                --shadow-lg: 0 10px 25px rgba(0,0,0,0.15);
            }
            body {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                background: var(--light);
                color: var(--dark);
            }
            .navbar {
                background: var(--white);
                padding: 1.25rem 2rem;
                box-shadow: var(--shadow-md);
            }
            .nav-container {
                max-width: 1400px;
                margin: 0 auto;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }
            .logo {
                font-size: 1.75rem;
                font-weight: 800;
                background: var(--gradient-primary);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                text-decoration: none;
            }
            .nav-links {
                display: flex;
                gap: 2rem;
                list-style: none;
            }
            .nav-links a {
                text-decoration: none;
                color: var(--dark);
                font-weight: 500;
            }
            .hero {
                background: var(--gradient-success);
                color: white;
                padding: 5rem 2rem;
                text-align: center;
            }
            .hero h1 {
                font-size: clamp(2.5rem, 5vw, 4rem);
                margin-bottom: 1rem;
                font-weight: 800;
            }
            .hero p {
                font-size: 1.3rem;
                margin-top: 1rem;
                opacity: 0.95;
            }
            .container {
                max-width: 1000px;
                margin: 0 auto;
                padding: 4rem 2rem;
            }
            .steps {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
                gap: 2rem;
                margin: 3rem 0;
            }
            .step-card {
                background: var(--white);
                padding: 2.5rem;
                border-radius: 20px;
                box-shadow: var(--shadow-md);
                text-align: center;
                transition: transform 0.3s, box-shadow 0.3s;
                border: 2px solid transparent;
            }
            .step-card:hover {
                transform: translateY(-5px);
                box-shadow: var(--shadow-lg);
                border-color: var(--success);
            }
            .step-number {
                background: var(--gradient-success);
                color: white;
                width: 60px;
                height: 60px;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 2rem;
                font-weight: bold;
                margin: 0 auto 1.5rem;
                box-shadow: var(--shadow-md);
            }
            .step-card h3 {
                margin-bottom: 1rem;
                color: var(--dark);
                font-size: 1.4rem;
            }
            .btn {
                display: inline-block;
                padding: 1.2rem 2.5rem;
                background: var(--gradient-primary);
                color: white;
                text-decoration: none;
                border-radius: 50px;
                font-weight: 600;
                margin: 1rem 0.5rem;
                transition: transform 0.3s, box-shadow 0.3s;
                box-shadow: var(--shadow-md);
            }
            .btn:hover {
                transform: translateY(-2px);
                box-shadow: var(--shadow-lg);
            }
            .info-box {
                background: var(--white);
                padding: 2.5rem;
                border-radius: 20px;
                margin: 2rem 0;
                border-left: 5px solid var(--success);
                box-shadow: var(--shadow-md);
            }
            .info-box h2, .info-box h3 {
                color: var(--dark);
                margin-bottom: 1rem;
            }
            .info-box ul {
                list-style: none;
                margin-top: 1.5rem;
                line-height: 2.2;
            }
            .info-box li {
                padding: 0.5rem 0;
                color: var(--dark);
            }
            .info-box li::before {
                content: "✓ ";
                color: var(--success);
                font-weight: bold;
                margin-right: 0.5rem;
            }
            code {
                background: var(--light);
                padding: 0.2rem 0.5rem;
                border-radius: 4px;
                font-family: monospace;
                color: var(--primary);
            }
        </style>
    </head>
    <body>
        <nav class="navbar">
            <div class="nav-container">
                <a href="/" class="logo">🌾 CROPSENSUS</a>
                <ul class="nav-links">
                    <li><a href="/">Home</a></li>
                    <li><a href="/for-farmers">For Farmers</a></li>
                    <li><a href="/api">API</a></li>
                    <li><a href="/docs">Documentation</a></li>
                </ul>
            </div>
        </nav>

        <section class="hero">
            <h1>👨‍🌾 For Kenyan Farmers</h1>
            <p>Register your land using your title deed number and get automatic updates about your crops!</p>
        </section>

        <div class="container">
            <div class="info-box">
                <h2>📋 What You Need</h2>
                <p style="margin-top: 1rem; font-size: 1.1rem;">
                    Just your <strong>Kenya title deed number</strong>! 
                    Format: <code>LR209/75/1234</code> or <code>CR123/45</code>
                </p>
            </div>

            <h2 style="text-align: center; margin: 3rem 0 1rem; font-size: 2.5rem; color: var(--dark);">How It Works</h2>
            <p style="text-align: center; color: var(--gray); margin-bottom: 2rem; font-size: 1.1rem;">
                Simple steps to start monitoring your crops
            </p>
            <div class="steps">
                <div class="step-card">
                    <div class="step-number">1</div>
                    <h3>Register Your Land</h3>
                    <p>Enter your title deed number. The system will locate your land automatically using GPS coordinates.</p>
                </div>
                <div class="step-card">
                    <div class="step-number">2</div>
                    <h3>View Your Land</h3>
                    <p>See your land on an interactive map with satellite imagery. Get real-time updates about your crops.</p>
                </div>
                <div class="step-card">
                    <div class="step-number">3</div>
                    <h3>Get Updates</h3>
                    <p>Receive automatic updates about crop types, health status, and alerts. Monitor your crops effortlessly.</p>
                </div>
            </div>

            <div style="text-align: center; margin: 4rem 0;">
                <h2 style="margin-bottom: 1.5rem; font-size: 2rem;">Ready to Get Started?</h2>
                <a href="/api" class="btn">Register Your Land →</a>
                <a href="/docs" class="btn" style="background: var(--gradient-success);">View API Docs →</a>
            </div>

            <div class="info-box">
                <h3>What You'll See</h3>
                <ul>
                    <li>🗺️ Interactive map showing your exact land location</li>
                    <li>🌾 Current crop type detected (maize, wheat, tea, etc.)</li>
                    <li>🏥 Health status with color indicators (green = healthy, yellow = moderate, red = stressed)</li>
                    <li>🛰️ Actual satellite images of your land</li>
                    <li>📊 NDVI visualization showing health zones</li>
                    <li>⚡ Automatic alerts for drought or crop stress</li>
                </ul>
            </div>
        </div>
    </body>
    </html>
    """
    return html_content


@router.get("/api", response_class=HTMLResponse)
async def api_welcome_page():
    """
    API welcome page - technical information for developers
    """
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <title>CROPSENSUS API - Documentation</title>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            :root {
                --primary: #667eea;
                --secondary: #764ba2;
                --dark: #2d3748;
                --gray: #718096;
                --light: #f7fafc;
                --white: #ffffff;
                --gradient-primary: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                --shadow-md: 0 4px 6px rgba(0,0,0,0.1);
                --shadow-lg: 0 10px 25px rgba(0,0,0,0.15);
            }
            body {
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                margin: 0;
                padding: 0;
                background: var(--gradient-primary);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 2rem;
            }
            .container {
                background: var(--white);
                border-radius: 25px;
                padding: 3.5rem;
                max-width: 900px;
                width: 100%;
                box-shadow: 0 25px 70px rgba(0,0,0,0.3);
            }
            .navbar {
                position: absolute;
                top: 30px;
                left: 30px;
            }
            .navbar a {
                color: white;
                text-decoration: none;
                padding: 0.75rem 1.5rem;
                background: rgba(255,255,255,0.2);
                border-radius: 50px;
                font-weight: 600;
                backdrop-filter: blur(10px);
                transition: background 0.3s;
            }
            .navbar a:hover {
                background: rgba(255,255,255,0.3);
            }
            h1 {
                color: var(--dark);
                margin-top: 0;
                font-size: 3rem;
                text-align: center;
                font-weight: 800;
            }
            .subtitle {
                text-align: center;
                color: var(--gray);
                font-size: 1.3rem;
                margin-bottom: 2.5rem;
                font-weight: 400;
            }
            .status {
                text-align: center;
                padding: 1rem;
                background: #c6f6d5;
                color: #22543d;
                border-radius: 12px;
                margin-bottom: 2.5rem;
                font-weight: 600;
                font-size: 1.1rem;
            }
            .links {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 1.5rem;
                margin-top: 2rem;
            }
            .link-card {
                background: var(--light);
                padding: 2rem;
                border-radius: 15px;
                text-decoration: none;
                color: var(--dark);
                border: 2px solid #e2e8f0;
                transition: all 0.3s;
                text-align: center;
            }
            .link-card:hover {
                border-color: var(--primary);
                transform: translateY(-5px);
                box-shadow: var(--shadow-lg);
            }
            .link-card h3 {
                margin: 0 0 0.75rem 0;
                color: var(--primary);
                font-size: 1.3rem;
                font-weight: 700;
            }
            .link-card p {
                margin: 0;
                color: var(--gray);
                font-size: 0.95rem;
            }
        </style>
    </head>
    <body>
        <div class="navbar">
            <a href="/">← Home</a>
        </div>
        <div class="container">
            <h1>🌾 CROPSENSUS API</h1>
            <p class="subtitle">The Intelligent Crop Awareness System for Africa</p>
            <div class="status">✅ API is running and ready</div>
            
            <div class="links">
                <a href="/docs" class="link-card">
                    <h3>📚 API Documentation</h3>
                    <p>Interactive Swagger UI - Test endpoints</p>
                </a>
                <a href="/redoc" class="link-card">
                    <h3>📖 ReDoc</h3>
                    <p>Alternative API documentation</p>
                </a>
                <a href="/api/v1/" class="link-card">
                    <h3>🔌 API Root</h3>
                    <p>Main API endpoint</p>
                </a>
                <a href="/api/v1/health" class="link-card">
                    <h3>🏥 Health Check</h3>
                    <p>Check API status</p>
                </a>
            </div>
        </div>
    </body>
    </html>
    """
    return html_content
