#!/usr/bin/env python3
"""
Trading AI Bot - Startup Script
Run this script to start the trading AI bot with proper configuration
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.11 or higher"""
    if sys.version_info < (3, 11):
        print("❌ Error: Python 3.11+ required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def check_virtual_env():
    """Check if running in virtual environment"""
    in_venv = hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    if not in_venv:
        print("⚠️  Warning: Not running in a virtual environment")
        print("Recommended: Create venv with 'python -m venv venv' and activate it")
    else:
        print("✅ Virtual environment detected")

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import fastapi
        import uvicorn
        import sqlalchemy
        import yfinance
        print("✅ All dependencies installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Install with: pip install -r requirements.txt")
        return False

def check_env_file():
    """Check if .env file exists"""
    if not Path(".env").exists():
        print("⚠️  .env file not found")
        print("Creating from .env.example...")
        if Path(".env.example").exists():
            os.system("copy .env.example .env" if sys.platform == "win32" else "cp .env.example .env")
            print("✅ .env file created (update with your API keys)")
        else:
            print("❌ .env.example not found")

def initialize_database():
    """Initialize the database"""
    print("Initializing database...")
    try:
        from src.database.database import init_db
        init_db()
        print("✅ Database initialized")
    except Exception as e:
        print(f"⚠️  Database initialization warning: {e}")

def start_server():
    """Start the FastAPI server"""
    print("\n" + "="*50)
    print("🚀 Starting Trading AI Bot Server")
    print("="*50 + "\n")
    
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn",
            "src.main:app",
            "--reload",
            "--host", "0.0.0.0",
            "--port", "8000"
        ], check=True)
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

def main():
    """Main startup sequence"""
    print("\n" + "="*50)
    print("🤖 Trading AI Bot - Startup")
    print("="*50 + "\n")
    
    # Checks
    check_python_version()
    check_virtual_env()
    
    if not check_dependencies():
        print("\n❌ Please install dependencies first:")
        print("   pip install -r requirements.txt")
        sys.exit(1)
    
    check_env_file()
    initialize_database()
    
    # Start server
    print("\n" + "="*50)
    print("📊 API Documentation:")
    print("   - Interactive: http://localhost:8000/docs")
    print("   - ReDoc: http://localhost:8000/redoc")
    print("="*50 + "\n")
    
    start_server()

if __name__ == "__main__":
    main()
