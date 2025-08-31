#!/usr/bin/env python3
"""
Test script for the FastAPI URL Safety Analyzer
Author: Sudarson Roy Pratihar

This script tests all API endpoints to ensure proper functionality
after server setup and deployment.
"""

import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import requests
import json

# Test the FastAPI server
def test_api():
    base_url = "http://localhost:8000"
    
    # Test root endpoint
    print("Testing root endpoint...")
    try:
        response = requests.get(f"{base_url}/")
        print(f"Root endpoint response: {response.json()}")
    except Exception as e:
        print(f"Root endpoint error: {e}")
    
    # Test health endpoint
    print("\nTesting health endpoint...")
    try:
        response = requests.get(f"{base_url}/health")
        print(f"Health endpoint response: {response.json()}")
    except Exception as e:
        print(f"Health endpoint error: {e}")
    
    # Test analyze endpoint
    print("\nTesting analyze endpoint...")
    try:
        test_data = {
            "url": "https://www.google.com",
            "context": "Testing with Google"
        }
        response = requests.post(f"{base_url}/analyze", json=test_data)
        print(f"Analyze endpoint response status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Analysis result: {json.dumps(result, indent=2)}")
        else:
            print(f"Error response: {response.text}")
    except Exception as e:
        print(f"Analyze endpoint error: {e}")

if __name__ == "__main__":
    test_api()