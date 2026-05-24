import os
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug: bool = True
    
    # Database
    database_url: str = "sqlite:///./storage/trading_strategies.db"
    
    # API Keys
    openai_api_key: str = ""
    alpha_vantage_api_key: str = ""
    finnhub_api_key: str = ""
    
    # Video Processing
    max_video_size_mb: int = 500
    temp_video_dir: str = "./storage/temp_videos"
    
    # Trading Parameters
    default_timeframe: str = "1h"
    default_symbols: str = "AAPL,GOOGL,MSFT,TSLA"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

@lru_cache()
def get_settings():
    return Settings()

settings = get_settings()
