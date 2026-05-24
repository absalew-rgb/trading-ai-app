from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from src.database.database import init_db
from src.api import strategies, data, health
from src.config import settings
from datetime import datetime

# Initialize database before app startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    init_db()
    print(f"🚀 Trading AI Bot started at {datetime.now()}")
    print(f"📊 Real-time data provider: Active")
    print(f"🎥 Video processor: Active")
    print(f"🤖 Strategy generator: Active")
    yield
    # Shutdown
    print("🛑 Trading AI Bot shutdown")

app = FastAPI(
    title="Trading AI Bot",
    description="AI-powered real-time trading strategy generator with video analysis",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router)
app.include_router(strategies.router)
app.include_router(data.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "🤖 Trading AI Bot API",
        "version": "1.0.0",
        "status": "running",
        "features": [
            "Real-time market data",
            "Video to strategy conversion",
            "AI-powered strategy generation",
            "Strategy improvement with feedback",
            "Backtesting capabilities"
        ],
        "endpoints": {
            "health": "/api/health",
            "strategies": "/api/strategies/list",
            "realtime_data": "/api/data/realtime/{symbol}",
            "video_to_strategy": "/api/data/video-to-strategy",
            "docs": "/docs"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )
