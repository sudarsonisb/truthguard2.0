#!/bin/bash

# Quick Restart Script for Spot-Fake Application
# Stops and then starts both frontend and backend servers

echo "🔄 Restarting Spot-Fake Application..."
echo ""

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Check if required scripts exist
QUICK_STOP_SCRIPT="$SCRIPT_DIR/quick-stop.sh"
QUICK_START_SCRIPT="$SCRIPT_DIR/quick-start.sh"

if [ ! -f "$QUICK_STOP_SCRIPT" ]; then
    echo "❌ Error: quick-stop.sh not found at $QUICK_STOP_SCRIPT"
    echo "💡 Make sure quick-stop.sh exists in the same directory as this script"
    exit 1
fi

if [ ! -f "$QUICK_START_SCRIPT" ]; then
    echo "❌ Error: quick-start.sh not found at $QUICK_START_SCRIPT"
    echo "💡 Make sure quick-start.sh exists in the same directory as this script"
    exit 1
fi

# Make sure scripts are executable
chmod +x "$QUICK_STOP_SCRIPT" 2>/dev/null
chmod +x "$QUICK_START_SCRIPT" 2>/dev/null

# Step 1: Stop the application
echo "🛑 Step 1: Stopping application..."
echo "=====================================---"
if ! "$QUICK_STOP_SCRIPT"; then
    echo "❌ Failed to stop application"
    echo "💡 You may need to manually stop running processes"
    echo ""
    echo "🔍 Current processes on relevant ports:"
    echo "   Port 8000: $(lsof -ti :8000 >/dev/null 2>&1 && echo 'Running' || echo 'Free')"
    echo "   Port 5173: $(lsof -ti :5173 >/dev/null 2>&1 && echo 'Running' || echo 'Free')"
    
    read -p "❓ Do you want to continue with restart anyway? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "🚫 Restart cancelled"
        exit 1
    fi
fi

echo ""
echo "⏳ Waiting 3 seconds before restart..."
sleep 3
echo ""

# Step 2: Start the application
echo "🚀 Step 2: Starting application..."
echo "=================================="
"$QUICK_START_SCRIPT"
if [[ $? -ne 0 ]]; then
    echo "❌ Failed to start application"
    echo ""
    echo "🔧 Troubleshooting steps:"
    echo "   1. Check if all dependencies are installed: ./install.sh"
    echo "   2. Verify environment variables are set properly"
    echo "   3. Check if ports 8000 and 5173 are available"
    echo "   4. Review any error messages above"
    echo ""
    echo "📖 For more help, check the README.md file"
    exit 1
fi

# Wait a moment for services to fully start
echo "⏳ Waiting for services to fully initialize..."
sleep 5

echo ""
echo "🎉 Restart completed successfully!"
echo ""
echo "🌐 Application should be available at:"
echo "   Frontend: http://localhost:5173"
echo "   Backend:  http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "💡 Useful commands:"
echo "   ./quick-stop.sh  - Stop the application"
echo "   ./quick-start.sh - Start the application"
echo "   ./quick-restart.sh - Restart the application (this script)"
echo ""