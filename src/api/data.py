from fastapi import APIRouter, HTTPException
from src.api.schemas import VideoAnalysisRequest, RealTimeDataResponse
from src.modules.video_processor import video_processor
from src.modules.strategy_generator import strategy_generator
from src.modules.data_provider import data_provider
from typing import List

router = APIRouter(prefix="/api/data", tags=["data"])

@router.post("/video-to-strategy")
async def convert_video_to_strategy(request: VideoAnalysisRequest):
    """Convert video link to trading strategy"""
    try:
        # Analyze video
        video_analysis = await video_processor.analyze_video(request.video_url)
        
        if "error" in video_analysis:
            raise HTTPException(status_code=400, detail=video_analysis["error"])
        
        # Generate strategy from video analysis
        strategy = await strategy_generator.generate_strategy_from_video(video_analysis)
        
        return {
            "status": "success",
            "video_url": request.video_url,
            "strategy": strategy,
            "message": "Strategy generated from video analysis"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing video: {str(e)}")

@router.get("/realtime/{symbol}", response_model=RealTimeDataResponse)
async def get_realtime_data(symbol: str):
    """Get real-time data for a specific symbol"""
    try:
        data = await data_provider.get_stock_data(symbol)
        if not data:
            raise HTTPException(status_code=404, detail=f"No data available for {symbol}")
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/realtime", response_model=dict)
async def get_multiple_realtime_data(symbols: str = "AAPL,GOOGL,MSFT"):
    """Get real-time data for multiple symbols"""
    try:
        symbol_list = [s.strip().upper() for s in symbols.split(",")]
        data = await data_provider.get_multiple_symbols(symbol_list)
        return {"symbols": data, "timestamp": str(__import__('datetime').datetime.now())}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/historical/{symbol}")
async def get_historical_data(symbol: str, start_date: str, end_date: str):
    """Get historical data for backtesting"""
    try:
        data = data_provider.get_historical_data(symbol, start_date, end_date)
        if not data:
            raise HTTPException(status_code=404, detail=f"No historical data for {symbol}")
        return {"symbol": symbol, "start_date": start_date, "end_date": end_date, "data": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
