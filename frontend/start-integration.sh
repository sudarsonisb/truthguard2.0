#!/bin/bash

# Spot-Fake Frontend-Backend Integration Startup Script
# Author: Sudarson Roy Pratihar

# Python command - explicitly use python3 for compatibility
PYTHONCMD=python3

echo "🚀 Starting Spot-Fake Frontend-Backend Integration"
echo "=================================================="

# Check if we're in the right directory
if [ ! -f "package.json" ]; then
    echo "❌ Error: Please run this script from the frontend directory"
    echo "   Expected: /path/to/spot-fake/frontend"
    exit 1
fi

# Install dependencies if node_modules doesn't exist
if [ ! -d "node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    npm install
    if [ $? -ne 0 ]; then
        echo "❌ Failed to install dependencies"
        exit 1
    fi
fi

echo "✅ Frontend dependencies ready"

# Check if backend is running
echo "🔍 Checking backend API connection..."
response=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/health 2>/dev/null)

if [ "$response" = "200" ]; then
    echo "✅ Backend API is running on port 8000"
else
    echo "⚠️  Backend API not detected on port 8000"
    echo ""
    echo "To start the backend server:"
    echo "  cd ../backend"
    echo "  $PYTHONCMD -m uvicorn spot_fake_backend.api.main:app --host 0.0.0.0 --port 8000 --reload"
    echo ""
    echo "Starting frontend anyway..."
fi

echo ""
echo "🌐 Starting frontend development server..."
echo "📍 Frontend will be available at: http://localhost:5173"
echo "📍 Backend API docs available at: http://localhost:8000/docs"
echo ""
echo "⏹️  Press Ctrl+C to stop"
echo ""

# Start the development server
npm run dev