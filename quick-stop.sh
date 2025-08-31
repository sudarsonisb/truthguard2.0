#!/bin/bash

# Quick Stop Script for Spot-Fake Application
# Stops both frontend and backend servers

echo "🛑 Stopping Spot-Fake Application..."

# Function to kill processes on specific ports
kill_port() {
    local port=$1
    local service_name=$2
    
    echo "🔍 Looking for processes on port $port ($service_name)..."
    
    # Find processes using the port
    local pids=$(lsof -ti :$port 2>/dev/null)
    
    if [ -n "$pids" ]; then
        echo "📡 Found $service_name processes: $pids"
        echo "🔄 Attempting graceful shutdown..."
        
        # Try graceful shutdown first
        kill $pids 2>/dev/null
        
        # Wait a moment for graceful shutdown
        sleep 2
        
        # Check if processes are still running
        local remaining_pids=$(lsof -ti :$port 2>/dev/null)
        
        if [ -n "$remaining_pids" ]; then
            echo "⚠️  Processes still running, forcing shutdown..."
            kill -9 $remaining_pids 2>/dev/null
            sleep 1
        fi
        
        # Final check
        local final_check=$(lsof -ti :$port 2>/dev/null)
        if [ -z "$final_check" ]; then
            echo "✅ $service_name stopped successfully"
        else
            echo "❌ Failed to stop $service_name"
        fi
    else
        echo "ℹ️  No $service_name processes found on port $port"
    fi
}

# Function to kill processes by name
kill_by_name() {
    local process_name=$1
    local service_name=$2
    
    echo "🔍 Looking for $process_name processes..."
    
    local pids=$(pgrep -f "$process_name" 2>/dev/null)
    
    if [ -n "$pids" ]; then
        echo "📡 Found $service_name processes: $pids"
        echo "🔄 Stopping $service_name..."
        
        # Try graceful shutdown first
        pkill -f "$process_name" 2>/dev/null
        
        # Wait a moment
        sleep 2
        
        # Check if still running and force kill if needed
        local remaining_pids=$(pgrep -f "$process_name" 2>/dev/null)
        if [ -n "$remaining_pids" ]; then
            echo "⚠️  Forcing shutdown of remaining processes..."
            pkill -9 -f "$process_name" 2>/dev/null
        fi
        
        echo "✅ $service_name stopped"
    else
        echo "ℹ️  No $service_name processes found"
    fi
}

# Stop backend (FastAPI/Uvicorn on port 8000)
kill_port 8000 "Backend (FastAPI)"

# Stop frontend (Vite dev server on port 5173)
kill_port 5173 "Frontend (Vite)"

# Also try to kill by process name as backup
kill_by_name "uvicorn" "Uvicorn processes"
kill_by_name "vite" "Vite processes"

echo ""
echo "🎉 Stop complete!"
echo ""
echo "📊 Current port status:"
echo "   Backend (8000): $(lsof -ti :8000 >/dev/null 2>&1 && echo '🔴 Still running' || echo '🟢 Stopped')"
echo "   Frontend (5173): $(lsof -ti :5173 >/dev/null 2>&1 && echo '🔴 Still running' || echo '🟢 Stopped')"
echo ""
echo "💡 To restart the application, run:"
echo "   ./quick-start.sh"
echo ""