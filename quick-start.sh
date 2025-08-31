#!/bin/bash

# Quick Development Startup Script
# Author: Sudarson Roy Pratihar
#
# Simple script to quickly START both servers.
# Run './install.sh' first to install dependencies.

# Python command - explicitly use python3 for compatibility
PYTHONCMD=python3

echo "🚀 Quick Start - Spot-Fake Application"
echo "======================================"

# Change to project root if not already there
if [[ ! -d "frontend" || ! -d "backend" ]]; then
    echo "❌ Run from project root directory"
    exit 1
fi

echo "✅ Starting backend server..."
cd backend

# Activate virtual environment if it exists
if [[ -d "venv" ]]; then
    source venv/bin/activate
elif [[ -d ".venv" ]]; then
    source .venv/bin/activate
fi

# Set Python path to include src directory
export PYTHONPATH="${PWD}/src:${PYTHONPATH}"

# Start backend server in background
echo "🔧 Launching backend server..."
nohup $PYTHONCMD -m uvicorn spot_fake_backend.api.main:app --host 0.0.0.0 --port 8000 --reload > ../backend.log 2>&1 &
BACKEND_PID=$!
echo "📊 Backend PID: $BACKEND_PID"
cd ..

# Wait a moment for backend to start
sleep 3

echo "✅ Starting frontend server..."
cd frontend
echo "🔧 Launching frontend server..."
nohup npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!
echo "📊 Frontend PID: $FRONTEND_PID"
cd ..

# Wait a moment for frontend to start
sleep 3

echo ""
echo "🎉 Servers started successfully!"
echo "📍 Frontend: http://localhost:5173"
echo "📍 Backend:  http://localhost:8000"
echo "📍 API Docs: http://localhost:8000/docs"
echo ""
echo "📊 Process Information:"
echo "   Backend PID:  $BACKEND_PID"
echo "   Frontend PID: $FRONTEND_PID"
echo ""
echo "📝 Log Files:"
echo "   Backend:  backend.log"
echo "   Frontend: frontend.log"
echo ""
echo "⏹️  To stop servers: ./quick-stop.sh"
echo "🔄 To restart: ./quick-restart.sh"
echo ""
echo "✅ Quick start completed! Servers are running in background."