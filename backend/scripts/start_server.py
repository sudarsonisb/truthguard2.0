#!/usr/bin/env python3
"""
Development server startup script for FastAPI URL Safety Analyzer
Author: Sudarson Roy Pratihar

This script provides an easy way to start the FastAPI development server
with auto-reload and proper configuration.
"""

import uvicorn
import os
import sys

# Add src to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(current_dir, '..', 'src')
sys.path.insert(0, src_path)

if __name__ == "__main__":
    # Get the current directory 
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("Starting FastAPI URL Safety Analyzer...")
    print("API will be available at: http://localhost:8000")
    print("Interactive docs at: http://localhost:8000/docs")
    print("Alternative docs at: http://localhost:8000/redoc")
    print("\nPress CTRL+C to stop the server")
    
    # Run the FastAPI application
    uvicorn.run(
        "spot_fake_backend.api.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes
        log_level="info"
    )