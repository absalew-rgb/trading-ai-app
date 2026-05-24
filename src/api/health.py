from fastapi import APIRouter
from src.api.schemas import HealthResponse
from datetime import datetime

router = APIRouter(prefix="/api", tags=["health"])

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }

@router.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Trading AI Bot API",
        "version": "1.0.0",
        "endpoints": [
            "/api/health",
            "/api/strategies/list",
            "/api/data/realtime/{symbol}",
            "/api/data/video-to-strategy"
        ]
    }
