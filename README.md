# 🤖 Trading AI Bot

**Advanced AI-powered real-time trading strategy generator with video analysis capabilities**

## Features

✅ **Real-time Market Data** - Stream live stock prices and technical indicators  
✅ **Video to Strategy** - Convert trading video links to automated strategies  
✅ **AI Strategy Generation** - Intelligent strategy creation using GPT-3.5  
✅ **Strategy Improvement** - Enhance strategies with feedback loop  
✅ **Backtesting** - Validate strategies with historical data  
✅ **Modular Architecture** - Easy to upgrade and extend  
✅ **REST API** - Full-featured FastAPI with auto-documentation  

## Project Structure

```
trading-ai-app/
├── src/
│   ├── main.py                 # FastAPI application entry point
│   ├── config.py               # Configuration management
│   ├── api/                    # API routes
│   │   ├── strategies.py       # Strategy management endpoints
│   │   ├── data.py            # Data and video endpoints
│   │   └── health.py          # Health check endpoint
│   ├── modules/                # Core business logic
│   │   ├── data_provider.py   # Real-time data fetcher
│   │   ├── video_processor.py # Video analysis
│   │   └── strategy_generator.py # AI strategy creation
│   └── database/               # Database models & setup
│       ├── models.py          # SQLAlchemy models
│       └── database.py        # Database configuration
├── storage/                    # Local storage (videos, temp files, database)
├── tests/                      # Unit tests
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
└── README.md                  # This file
```

## Installation

### Prerequisites
- Python 3.11+
- Windows, macOS, or Linux

### Step 1: Clone/Navigate to Project
```bash
cd c:\Users\Hp Store\Desktop\trading-ai-app
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment
```bash
# Copy example env file
copy .env.example .env

# Edit .env with your API keys (optional but recommended)
```

### Step 5: Initialize Database
```bash
python -c "from src.database.database import init_db; init_db()"
```

## Quick Start

### Start the Server
```bash
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

Server will be available at: **http://localhost:8000**

### API Documentation
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Health Check
```bash
GET /api/health
```

### Real-time Market Data
```bash
# Get single symbol
GET /api/data/realtime/AAPL

# Get multiple symbols
GET /api/data/realtime?symbols=AAPL,GOOGL,MSFT
```

### Video to Strategy Conversion
```bash
POST /api/data/video-to-strategy
Content-Type: application/json

{
  "video_url": "https://youtube.com/watch?v=..."
}
```

### Strategies Management
```bash
# Create strategy
POST /api/strategies/create

# List strategies
GET /api/strategies/list

# Get strategy details
GET /api/strategies/{strategy_id}

# Improve strategy
POST /api/strategies/{strategy_id}/improve
{
  "feedback": "Make it more aggressive"
}

# Activate strategy
POST /api/strategies/{strategy_id}/activate

# Delete strategy
DELETE /api/strategies/{strategy_id}
```

## Configuration

Edit `.env` file to customize:

```env
# API Server
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=true

# Database
DATABASE_URL=sqlite:///./storage/trading_strategies.db

# OpenAI API (for AI strategy generation)
OPENAI_API_KEY=sk-...

# Real-time Data Providers
ALPHA_VANTAGE_API_KEY=...
FINNHUB_API_KEY=...

# Trading Parameters
DEFAULT_TIMEFRAME=1h
DEFAULT_SYMBOLS=AAPL,GOOGL,MSFT,TSLA
```

## Usage Examples

### Example 1: Generate Strategy from Video
```bash
curl -X POST "http://localhost:8000/api/data/video-to-strategy" \
  -H "Content-Type: application/json" \
  -d '{"video_url": "https://youtube.com/watch?v=..."}'
```

### Example 2: Get Real-time Data
```bash
curl "http://localhost:8000/api/data/realtime/AAPL"
```

### Example 3: Create Custom Strategy
```bash
curl -X POST "http://localhost:8000/api/strategies/create" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Strategy",
    "description": "Custom trading strategy",
    "strategy_type": "trend_following",
    "entry_signal": "Price > 20-day MA",
    "exit_signal": "Price < 20-day MA",
    "stop_loss": 2.0,
    "take_profit": 5.0,
    "timeframe": "1h",
    "symbols": "AAPL,GOOGL"
  }'
```

## Upgrading & Extending

### Add New Strategy Type
1. Edit `src/modules/strategy_generator.py`
2. Add new strategy template in `_generate_default_strategy()`
3. Update API in `src/api/strategies.py`

### Add New Data Provider
1. Create new provider in `src/modules/`
2. Implement `get_data()` and `get_multiple_symbols()` methods
3. Integrate into `src/api/data.py`

### Add New Analysis Feature
1. Create module in `src/modules/`
2. Add API routes in `src/api/`
3. Integrate with database models if needed

## Database Schema

### TradingStrategy
- Stores strategy definitions
- Tracks performance metrics
- Maintains version history

### RealTimeData
- Caches current market prices
- Stores OHLCV data
- Indexed by symbol and timestamp

### StrategyBacktest
- Stores backtest results
- Tracks performance metrics
- Used for strategy validation

## Performance Tips

1. **Caching**: Real-time data is cached to reduce API calls
2. **Async Processing**: All data operations are non-blocking
3. **Database Indexing**: Queries are optimized with indexes
4. **Video Processing**: Large videos are cached locally

## Troubleshooting

### Video Processing Fails
- Ensure yt-dlp is installed: `pip install yt-dlp`
- Check video URL is public and accessible
- Check storage/temp_videos directory exists

### No Real-time Data
- Verify internet connection
- Check symbol validity (e.g., AAPL, GOOGL)
- Ensure yfinance API is accessible

### OpenAI Integration Issues
- Set OPENAI_API_KEY in .env
- Verify API key is valid
- Check API quota/billing

## Development

### Running Tests
```bash
pytest tests/
```

### Linting
```bash
flake8 src/
```

### Format Code
```bash
black src/
```

## Future Enhancements

🎯 Real-time strategy execution  
🎯 Advanced technical analysis  
🎯 Multi-symbol portfolio management  
🎯 Risk management automation  
🎯 Machine learning model integration  
🎯 WebSocket streaming for live updates  
🎯 Mobile app support  
🎯 Cloud deployment (AWS, Azure)  

## License

MIT License - Feel free to use for personal or commercial purposes

## Support

For issues or questions:
1. Check this README
2. Review API documentation at /docs
3. Check console logs for error details

---

**Happy Trading! 📈**
