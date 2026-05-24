from fastapi import APIRouter, Depends, HTTPException, File, UploadFile
from sqlalchemy.orm import Session
from src.database.database import get_db
from src.database.models import TradingStrategy
from src.api.schemas import StrategyCreate, StrategyResponse, StrategyImprovementRequest
from src.modules.strategy_generator import strategy_generator
from src.modules.video_processor import video_processor
from typing import List

router = APIRouter(prefix="/api/strategies", tags=["strategies"])

@router.post("/create", response_model=StrategyResponse)
async def create_strategy(strategy: StrategyCreate, db: Session = Depends(get_db)):
    """Create a new trading strategy"""
    db_strategy = TradingStrategy(**strategy.dict())
    db.add(db_strategy)
    db.commit()
    db.refresh(db_strategy)
    return db_strategy

@router.get("/list", response_model=List[StrategyResponse])
async def list_strategies(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """List all trading strategies"""
    strategies = db.query(TradingStrategy).offset(skip).limit(limit).all()
    return strategies

@router.get("/{strategy_id}", response_model=StrategyResponse)
async def get_strategy(strategy_id: int, db: Session = Depends(get_db)):
    """Get a specific strategy by ID"""
    strategy = db.query(TradingStrategy).filter(TradingStrategy.id == strategy_id).first()
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    return strategy

@router.post("/{strategy_id}/improve", response_model=StrategyResponse)
async def improve_strategy(strategy_id: int, improvement: StrategyImprovementRequest, db: Session = Depends(get_db)):
    """Improve an existing strategy with AI"""
    strategy = db.query(TradingStrategy).filter(TradingStrategy.id == strategy_id).first()
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    # Generate improved version
    strategy_dict = {
        "strategy_type": strategy.strategy_type,
        "entry_signal": strategy.entry_signal,
        "exit_signal": strategy.exit_signal,
        "stop_loss": strategy.stop_loss,
        "take_profit": strategy.take_profit,
    }
    
    improved = await strategy_generator.improve_strategy(strategy_dict, improvement.feedback)
    
    # Update strategy
    for key, value in improved.items():
        if hasattr(strategy, key):
            setattr(strategy, key, value)
    
    db.commit()
    db.refresh(strategy)
    return strategy

@router.post("/{strategy_id}/activate")
async def activate_strategy(strategy_id: int, db: Session = Depends(get_db)):
    """Activate a strategy"""
    strategy = db.query(TradingStrategy).filter(TradingStrategy.id == strategy_id).first()
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    strategy.is_active = True
    db.commit()
    return {"message": "Strategy activated", "strategy_id": strategy_id}

@router.delete("/{strategy_id}")
async def delete_strategy(strategy_id: int, db: Session = Depends(get_db)):
    """Delete a strategy"""
    strategy = db.query(TradingStrategy).filter(TradingStrategy.id == strategy_id).first()
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    db.delete(strategy)
    db.commit()
    return {"message": "Strategy deleted", "strategy_id": strategy_id}
