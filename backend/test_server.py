#!/usr/bin/env python3
"""
Quick Test Server Startup
Author: Sudarson Roy Pratihar

Starts the FastAPI server for testing Safe Browsing integration
"""

import sys
import os
import subprocess
from pathlib import Path

def start_test_server():
    """Start the FastAPI server for testing"""
    
    # Get the backend directory
    backend_dir = Path(__file__).parent
    
    # Change to backend directory
    os.chdir(backend_dir)
    
    print("🚀 Starting FastAPI server for Safe Browsing tests...")
    print("📍 Backend directory:", backend_dir)
    
    # Set Python path
    src_dir = backend_dir / "src"
    env = os.environ.copy()
    env['PYTHONPATH'] = str(src_dir)
    
    try:
        # Start the server using uvicorn
        cmd = [
            sys.executable, "-m", "uvicorn",
            "spot_fake_backend.api.main:app",
            "--host", "0.0.0.0",
            "--port", "8000",
            "--reload"
        ]
        
        print(f"📋 Command: {' '.join(cmd)}")
        print("🌐 Server will be available at: http://localhost:8000")
        print("📚 API docs will be available at: http://localhost:8000/docs")
        print("\n⏹️  Press Ctrl+C to stop the server\n")
        
        # Run the server
        subprocess.run(cmd, env=env)
        
    except KeyboardInterrupt:
        print("\n⏹️  Server stopped by user")
    except Exception as e:
        print(f"❌ Failed to start server: {str(e)}")
        print("\n🔧 Troubleshooting:")
        print("1. Make sure you're in the backend directory")
        print("2. Install dependencies: pip install -r config/requirements.txt")
        print("3. Check that your .env file is configured")

if __name__ == "__main__":
    start_test_server()