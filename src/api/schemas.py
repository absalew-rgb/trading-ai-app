from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: str


class StrategyCreate(BaseModel):
    name: str
    description: Optional[str] = ""
    video_url: Optional[str] = None
    strategy_type: str = "trend_following"
    entry_signal: str = ""
    exit_signal: str = ""
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    timeframe: str = "1h"
    symbols: str = "AAPL,GOOGL,MSFT,TSLA"


class StrategyResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    video_url: Optional[str] = None
    strategy_type: Optional[str] = None
    entry_signal: Optional[str] = None
    exit_signal: Optional[str] = None
    stop_loss: Optional[float] = None
    take_profit: Optional[float] = None
    timeframe: Optional[str] = None
    symbols: Optional[str] = None
    confidence_score: Optional[float] = None
    is_active: Optional[bool] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    ai_generated: Optional[bool] = None
    performance_metrics: Optional[str] = None

    class Config:
        from_attributes = True


class StrategyImprovementRequest(BaseModel):
    feedback: str


class VideoAnalysisRequest(BaseModel):
    video_url: str


class RealTimeDataResponse(BaseModel):
    symbol: str
    price: float
    open: float
    high: float
    low: float
    volume: float
    timestamp: str
    change_percent: float
