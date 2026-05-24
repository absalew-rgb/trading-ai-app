from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class TradingStrategy(Base):
    __tablename__ = "trading_strategies"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(Text)
    video_url = Column(String)
    strategy_type = Column(String)  # trend_following, mean_reversion, etc.
    entry_signal = Column(Text)
    exit_signal = Column(Text)
    stop_loss = Column(Float)
    take_profit = Column(Float)
    timeframe = Column(String)
    symbols = Column(String)  # comma-separated
    confidence_score = Column(Float)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    ai_generated = Column(Boolean, default=True)
    performance_metrics = Column(Text)  # JSON string

class RealTimeData(Base):
    __tablename__ = "realtime_data"
    
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String, index=True)
    price = Column(Float)
    volume = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    high = Column(Float)
    low = Column(Float)
    open = Column(Float)
    close = Column(Float)
    change_percent = Column(Float)

class StrategyBacktest(Base):
    __tablename__ = "strategy_backtests"
    
    id = Column(Integer, primary_key=True, index=True)
    strategy_id = Column(Integer)
    symbol = Column(String)
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    total_return = Column(Float)
    win_rate = Column(Float)
    max_drawdown = Column(Float)
    sharpe_ratio = Column(Float)
    profit_factor = Column(Float)
    num_trades = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
