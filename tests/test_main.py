import pytest
import asyncio
from src.modules.data_provider import data_provider
from src.modules.strategy_generator import strategy_generator
from src.modules.video_processor import video_processor

class TestDataProvider:
    """Test real-time data provider"""
    
    @pytest.mark.asyncio
    async def test_get_stock_data(self):
        """Test fetching stock data"""
        data = await data_provider.get_stock_data("AAPL")
        assert data is not None
        assert "symbol" in data
        assert "price" in data
    
    @pytest.mark.asyncio
    async def test_get_multiple_symbols(self):
        """Test fetching multiple symbols"""
        data = await data_provider.get_multiple_symbols(["AAPL", "GOOGL"])
        assert len(data) == 2

class TestStrategyGenerator:
    """Test strategy generator"""
    
    @pytest.mark.asyncio
    async def test_generate_default_strategy(self):
        """Test generating default strategy"""
        strategy = strategy_generator._generate_default_strategy()
        assert "strategy_type" in strategy
        assert "entry_signal" in strategy
        assert "exit_signal" in strategy

class TestVideoProcessor:
    """Test video processor"""
    
    def test_processor_initialization(self):
        """Test video processor can be initialized"""
        assert video_processor is not None
        assert hasattr(video_processor, 'analyze_video')
