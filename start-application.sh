#!/bin/bash

# Spot-Fake Application Startup Script (Unix/Linux/macOS)
# Author: Sudarson Roy Pratihar
# 
# This script starts both the FastAPI backend and React frontend servers
# for the complete Spot-Fake URL safety analyzer application on Unix systems.

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Python command - explicitly use python3 for compatibility
PYTHONCMD=python3

# Pip command - explicitly use pip3 for compatibility
PIPCMD=pip3

# Print colored output
print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

print_header() {
    echo -e "${BLUE}=================================================="
    echo -e "🚀 Spot-Fake Application Startup (Unix/Linux/macOS)"
    echo -e "   URL Safety Analyzer with AI Integration"
    echo -e "   Author: Sudarson Roy Pratihar"
    echo -e "==================================================${NC}"
    echo
}

# Check if we're in the correct directory
check_project_root() {
    if [[ ! -d "frontend" || ! -d "backend" ]]; then
        print_error "Please run this script from the project root directory"
        print_info "Expected structure: PROJECT_ROOT/frontend and PROJECT_ROOT/backend"
        exit 1
    fi
    print_success "Project root directory verified"
}

# Check if Node.js is installed
check_nodejs() {
    if ! command -v node &> /dev/null; then
        print_error "Node.js is not installed. Please install Node.js from https://nodejs.org/"
        exit 1
    fi
    print_success "Node.js found: $(node --version)"
}

# Check if Python 3 is installed
check_python() {
    if ! command -v $PYTHONCMD &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3.13.0 or later"
        print_info "Visit https://www.python.org/downloads/ to download Python 3.13.0+"
        exit 1
    fi
    
    # Check Python version
    PYTHON_VERSION=$($PYTHONCMD --version 2>&1 | cut -d' ' -f2)
    print_success "Python 3 found: v${PYTHON_VERSION}"
    
    # Verify Python version is 3.13.0 or higher (required for python-whois compatibility)
    if $PYTHONCMD -c "import sys; exit(0 if sys.version_info >= (3, 13) else 1)"; then
        print_success "Python version meets requirements (3.13.0+)"
    else
        print_warning "Python version ${PYTHON_VERSION} detected. Recommended: 3.13.0+ for full compatibility"
    fi
}

# Setup frontend dependencies
setup_frontend() {
    print_info "Setting up frontend dependencies..."
    cd frontend
    
    if [[ ! -d "node_modules" ]]; then
        print_info "Installing frontend dependencies..."
        npm install
        if [[ $? -ne 0 ]]; then
            print_error "Failed to install frontend dependencies"
            exit 1
        fi
    else
        print_success "Frontend dependencies already installed"
    fi
    
    print_success "Frontend setup complete"
    cd ..
}

# Setup backend dependencies
setup_backend() {
    print_info "Setting up backend dependencies..."
    cd backend
    
    # Create virtual environment if it doesn't exist
    if [[ ! -d "venv" && ! -d ".venv" ]]; then
        print_info "Creating Python virtual environment..."
        $PYTHONCMD -m venv venv
    fi
    
    # Activate virtual environment
    if [[ -d "venv" ]]; then
        source venv/bin/activate
    elif [[ -d ".venv" ]]; then
        source .venv/bin/activate
    fi
    
    # Install dependencies
    if [[ -f "config/requirements.txt" ]]; then
        print_info "Installing backend dependencies..."
        $PIPCMD install -r config/requirements.txt
        if [[ $? -ne 0 ]]; then
            print_error "Failed to install backend dependencies"
            exit 1
        fi
    else
        print_warning "requirements.txt not found in config/ directory"
    fi
    
    print_success "Backend setup complete"
    cd ..
}

# Check backend configuration
check_backend_config() {
    print_info "Checking backend configuration..."
    
    if [[ -f "config/.env" ]]; then
        print_success "Environment configuration file found"
        
        # Check for required API keys (look for non-empty values)
        if grep -q "^GEMINI_API_KEY=." config/.env && ! grep -q "^GEMINI_API_KEY=your_api_key_here" config/.env; then
            print_success "Gemini API key configured"
        else
            print_warning "Gemini API key not configured (required for Pro Add-on features)"
        fi
        
        if grep -q "^SAFE_BROWSING_API_KEY=." config/.env && ! grep -q "^SAFE_BROWSING_API_KEY=your_api_key_here" config/.env; then
            print_success "Safe Browsing API key configured"
        else
            print_warning "Safe Browsing API key not configured (recommended for threat detection)"
        fi
    else
        print_warning "Environment configuration file not found"
        print_info "Copy config/.env.sample to config/.env and configure API keys"
    fi
}

# Function to check if a port is in use
check_port() {
    local port=$1
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        return 0  # Port is in use
    else
        return 1  # Port is free
    fi
}

# Kill existing processes on ports
cleanup_ports() {
    print_info "Checking for existing processes..."
    
    # Check backend port (8000)
    if check_port 8000; then
        print_warning "Port 8000 is in use. Attempting to free it..."
        lsof -ti:8000 | xargs kill -9 2>/dev/null || true
        sleep 2
    fi
    
    # Check frontend port (5173)
    if check_port 5173; then
        print_warning "Port 5173 is in use. Attempting to free it..."
        lsof -ti:5173 | xargs kill -9 2>/dev/null || true
        sleep 2
    fi
}

# Start backend server
start_backend() {
    print_info "Starting FastAPI backend server..."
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
    $PYTHONCMD -m uvicorn spot_fake_backend.api.main:app --host 0.0.0.0 --port 8000 --reload > ../backend.log 2>&1 &
    BACKEND_PID=$!
    
    cd ..
    
    # Wait for backend to start
    print_info "Waiting for backend to start..."
    sleep 8
    
    # Check if backend is running
    if curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/health | grep -q "200"; then
        print_success "Backend server started successfully on http://localhost:8000"
        print_info "API Documentation: http://localhost:8000/docs"
    else
        print_error "Backend server failed to start"
        print_info "Check backend.log for details"
        exit 1
    fi
}

# Start frontend server
start_frontend() {
    print_info "Starting React frontend development server..."
    cd frontend
    
    # Start frontend server in background
    npm run dev > ../frontend.log 2>&1 &
    FRONTEND_PID=$!
    
    cd ..
    
    # Wait for frontend to start
    print_info "Waiting for frontend to start..."
    sleep 10
    
    # Check if frontend is running
    if curl -s -o /dev/null -w "%{http_code}" http://localhost:5173 | grep -q "200"; then
        print_success "Frontend server started successfully on http://localhost:5173"
    else
        print_error "Frontend server failed to start"
        print_info "Check frontend.log for details"
        exit 1
    fi
}

# Display running information
show_running_info() {
    echo
    print_success "🎉 Spot-Fake Application Started Successfully!"
    echo
    echo -e "${GREEN}📍 Access URLs:${NC}"
    echo -e "   Frontend:  ${BLUE}http://localhost:5173${NC}"
    echo -e "   Backend:   ${BLUE}http://localhost:8000${NC}"
    echo -e "   API Docs:  ${BLUE}http://localhost:8000/docs${NC}"
    echo
    echo -e "${GREEN}🔧 Available Features:${NC}"
    echo -e "   ⚡ Smart Shield    - Ultra-fast analysis (&lt;1s)"
    echo -e "   🔍 Insight Shield  - Deep analysis (10-30s)"
    echo -e "   🛡️  Safe Browsing   - Google threat detection"
    echo -e "   🤖 Pro Add-on     - AI-powered explanations"
    echo
    echo -e "${GREEN}📊 Process Information:${NC}"
    echo -e "   Backend PID:  ${BACKEND_PID}"
    echo -e "   Frontend PID: ${FRONTEND_PID}"
    echo
    echo -e "${GREEN}📝 Log Files:${NC}"
    echo -e "   Backend:  backend.log"
    echo -e "   Frontend: frontend.log"
    echo
    echo -e "${YELLOW}⏹️  To stop the application:${NC}"
    echo -e "   Press Ctrl+C or run: ./quick-stop.sh"
    echo -e "   Manual stop: kill ${BACKEND_PID} ${FRONTEND_PID}"
    echo
}

# Cleanup function
cleanup() {
    echo
    print_info "Shutting down application..."
    
    if [[ -n "${BACKEND_PID}" ]] && kill -0 "${BACKEND_PID}" 2>/dev/null; then
        kill "${BACKEND_PID}" 2>/dev/null
        print_success "Backend server stopped"
    fi
    
    if [[ -n "${FRONTEND_PID}" ]] && kill -0 "${FRONTEND_PID}" 2>/dev/null; then
        kill "${FRONTEND_PID}" 2>/dev/null
        print_success "Frontend server stopped"
    fi
    
    print_success "Application stopped successfully"
    exit 0
}

# Set up signal handlers
trap cleanup SIGINT SIGTERM

# Main execution
main() {
    print_header
    
    # Pre-flight checks
    check_project_root
    check_nodejs
    check_python
    
    # Setup
    setup_frontend
    setup_backend
    check_backend_config
    cleanup_ports
    
    # Start servers
    start_backend
    start_frontend
    
    # Show information
    show_running_info
    
    # Keep script running
    print_info "Application is running. Press Ctrl+C to stop."
    while true; do
        sleep 1
    done
}

# Run main function
main "$@"