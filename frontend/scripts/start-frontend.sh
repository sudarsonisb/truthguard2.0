#!/bin/bash

# Frontend Development Server Startup Script
# Author: Sudarson Roy Pratihar
#
# Dedicated script to start ONLY the frontend development server.
# Use this when you want to run frontend independently or when backend is already running.
# 
# Usage: Run from frontend/scripts/ directory:
#   ./start-frontend.sh
# Or from project root:
#   ./frontend/scripts/start-frontend.sh

echo "🎨 Starting Frontend Development Server"
echo "====================================="

# Navigate to frontend directory (go up from scripts/ to frontend/)
cd "$(dirname "$0")/.."

# Check if we're in the frontend directory
if [[ ! -f "package.json" ]]; then
    echo "❌ package.json not found!"
    echo "🔧 This script should be run from the frontend/scripts/ directory"
    echo "🔧 Current directory: $(pwd)"
    exit 1
fi

# Verify we're in the correct frontend directory
echo "📁 Working directory: $(pwd)"

# Check if node_modules exists
if [[ ! -d "node_modules" ]]; then
    echo "⚠️  node_modules not found. Installing dependencies..."
    echo "📦 Running npm install..."
    npm install
    
    if [[ $? -ne 0 ]]; then
        echo "❌ Failed to install dependencies"
        exit 1
    fi
    echo "✅ Dependencies installed successfully"
fi

# Check if npm is available
if ! command -v npm &> /dev/null; then
    echo "❌ npm is not installed or not in PATH"
    echo "🔧 Please install Node.js and npm"
    exit 1
fi

# Check if port 5173 is already in use
if lsof -ti :5173 >/dev/null 2>&1; then
    echo "⚠️  Port 5173 is already in use"
    echo "🔍 Checking what's running on port 5173..."
    lsof -ti :5173 | xargs ps -p
    echo ""
    read -p "🤔 Do you want to stop the existing process and continue? (y/N): " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "🛑 Stopping existing process on port 5173..."
        lsof -ti :5173 | xargs kill -9
        sleep 2
    else
        echo "❌ Canceled by user"
        exit 1
    fi
fi

echo ""
echo "🚀 Starting Vite development server..."
echo "📍 Frontend will be available at: http://localhost:5173"
echo "🔄 Hot reload enabled - changes will be reflected automatically"
echo ""
echo "💡 Press CTRL+C to stop the server"
echo "💡 Make sure the backend is running on http://localhost:8000 for full functionality"
echo ""

# Start the development server
npm run dev