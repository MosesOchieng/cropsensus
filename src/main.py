"""
Main FastAPI Application for CROPSENSUS
"""
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.middleware.cors import CORSMiddleware
import logging
import uvicorn

from config import settings
from src.api.routes import router
from src.models.database import init_db

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="The Intelligent Crop Awareness System for Africa - Satellite-powered, GPS-linked, AI crop sensing platform",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include web pages FIRST (so root "/" is handled by landing page, not API)
try:
    from src.api.pages import router as pages_router
    app.include_router(pages_router, tags=["pages"])
except ImportError:
    pass

# Include API routers AFTER pages (with prefix to avoid conflicts)
app.include_router(router, prefix=settings.API_PREFIX)


# Root "/" is now handled by pages_router (landing page)
# "/api" is handled by pages_router (API welcome page)
# "/for-farmers" is handled by pages_router (farmer landing page)


@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    logger.info(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    
    # Initialize database
    try:
        init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Error initializing database: {e}")
    
    logger.info(f"API available at http://{settings.API_HOST}:{settings.API_PORT}")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info(f"Shutting down {settings.APP_NAME}")


if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG,
        log_level="info"
    )

