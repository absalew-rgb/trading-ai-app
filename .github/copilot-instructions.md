# .github/copilot-instructions.md

# Trading AI Bot - Copilot Instructions

This file contains instructions for Copilot to assist with development of the Trading AI Bot project.

## Project Overview
Trading AI Bot is an advanced AI-powered real-time trading strategy generator with video analysis capabilities.

## Architecture

### Components
1. **API Layer** (`src/api/`)
   - Routes for strategies, data, and health checks
   - Pydantic schemas for request/response validation
   - CORS enabled for cross-origin requests

2. **Business Logic** (`src/modules/`)
   - Data Provider: Real-time market data via yfinance
   - Video Processor: Extract insights from video links
   - Strategy Generator: AI-powered strategy creation

3. **Database** (`src/database/`)
   - SQLAlchemy ORM models
   - Three main tables: TradingStrategy, RealTimeData, StrategyBacktest
   - SQLite for development, configurable for production

4. **Configuration** (`src/config.py`)
   - Environment-based settings using Pydantic
   - API keys for OpenAI, Alpha Vantage, Finnhub
   - Customizable trading parameters

## Development Guidelines

### Adding New Features
1. Create appropriate module in `src/modules/` or route in `src/api/`
2. Define Pydantic schemas in `src/api/schemas.py` if needed
3. Add database models in `src/database/models.py` if persistence is needed
4. Update API documentation in README.md

### Code Style
- Follow PEP 8
- Use async/await for I/O operations
- Add type hints to all functions
- Document complex logic with docstrings

### Testing
- Add unit tests to `tests/` directory
- Use pytest for testing framework
- Test async functions with `@pytest.mark.asyncio`

## Key Technologies
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM
- **yfinance** - Market data
- **OpenAI GPT** - Strategy generation
- **yt-dlp** - Video downloading
- **Pydantic** - Data validation

## API Patterns
- RESTful endpoints following HTTP standards
- Request validation with Pydantic models
- Error handling with HTTPException
- Database queries using SQLAlchemy sessions

## Environment Configuration
Required environment variables in `.env`:
- OPENAI_API_KEY (for AI strategy generation)
- DATABASE_URL (database connection string)
- API_HOST, API_PORT (server configuration)

## Common Tasks

### To add a new trading strategy type:
1. Update `_generate_default_strategy()` in `src/modules/strategy_generator.py`
2. Add strategy parameters to `StrategyCreate` schema
3. Update strategy generation logic in `generate_strategy_from_video()`

### To add a new data source:
1. Create new provider class in `src/modules/`
2. Implement `get_data()` and `get_multiple_symbols()` methods
3. Add routes in `src/api/data.py`
4. Update configuration in `.env`

### To add database persistence:
1. Define model in `src/database/models.py`
2. Add CRUD operations in appropriate API route
3. Include in `src/database/models.py` imports
4. Run `init_db()` to create tables

## Deployment Notes
- Application is production-ready with FastAPI
- Uses SQLite for development (upgrade to PostgreSQL for production)
- API is fully documented at `/docs` endpoint
- Supports environment-based configuration
