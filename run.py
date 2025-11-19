#!/usr/bin/env python3
"""
Entry point for running CROPSENSUS API
"""
import uvicorn
from config import settings

if __name__ == "__main__":
    uvicorn.run(
        "src.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG,
        log_level="info"
    )

