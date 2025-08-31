#!/bin/bash

# Spot-Fake Application Installation Script
# Author: Sudarson Roy Pratihar
# 
# This script installs all dependencies for both frontend and backend.
# Run this ONCE before using './start-application.sh'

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
    echo -e "📦 Spot-Fake Application Installation"
    echo -e "   Setting up dependencies and environment"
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
        print_info "Required: Node.js 16.0+ for frontend development"
        exit 1
    fi
    print_success "Node.js found: $(node --version)"
}

# Check if Python is installed
check_python() {
    if ! command -v $PYTHONCMD &> /dev/null; then
        print_error "Python 3 is not installed. Please install Python 3.13.0 or later"
        print_info "Required: Python 3.13.0+ for FastAPI backend compatibility"
        exit 1
    fi
    
    # Check Python version
    PYTHON_VERSION=$($PYTHONCMD --version 2>&1 | cut -d' ' -f2)
    print_success "Python 3 found: $PYTHON_VERSION"
    
    # Warn if not Python 3.13+
    if [[ ! "$PYTHON_VERSION" =~ ^3\.1[3-9]\. ]]; then
        print_warning "Python 3.13.0+ recommended for best compatibility"
    fi
}

# Install frontend dependencies
install_frontend() {
    print_info "Installing frontend dependencies..."
    cd frontend
    
    # Clean install
    if [[ -d "node_modules" ]]; then
        print_info "Cleaning existing node_modules..."
        rm -rf node_modules
    fi
    
    print_info "Running npm install..."
    npm install
    if [[ $? -ne 0 ]]; then
        print_error "Failed to install frontend dependencies"
        exit 1
    fi
    
    print_success "Frontend dependencies installed successfully"
    cd ..
}

# Install backend dependencies
install_backend() {
    print_info "Installing backend dependencies..."
    cd backend
    
    # Create virtual environment
    if [[ -d "venv" ]]; then
        print_info "Removing existing virtual environment..."
        rm -rf venv
    fi
    
    print_info "Creating Python virtual environment..."
    $PYTHONCMD -m venv venv
    
    # Activate virtual environment
    print_info "Activating virtual environment..."
    source venv/bin/activate
    
    # Upgrade pip3
    print_info "Upgrading pip3..."
    $PIPCMD install --upgrade pip
    
    # Install dependencies
    if [[ -f "config/requirements.txt" ]]; then
        print_info "Installing Python packages from requirements.txt..."
        $PIPCMD install -r config/requirements.txt
        if [[ $? -ne 0 ]]; then
            print_error "Failed to install backend dependencies"
            exit 1
        fi
    else
        print_error "requirements.txt not found in config/ directory"
        print_info "Expected location: backend/config/requirements.txt"
        exit 1
    fi
    
    print_success "Backend dependencies installed successfully"
    cd ..
}

# Setup environment configuration
setup_environment() {
    print_info "Setting up environment configuration..."
    
    # Check if .env exists
    if [[ ! -f "backend/config/.env" ]]; then
        if [[ -f "backend/config/.env.sample" ]]; then
            print_info "Creating .env file from template..."
            cp backend/config/.env.sample backend/config/.env
            print_warning "Please configure API keys in backend/config/.env"
            print_info "Required: GEMINI_API_KEY and SAFE_BROWSING_API_KEY"
        else
            print_warning "No .env.sample file found"
            print_info "You may need to configure environment variables manually"
        fi
    else
        print_success "Environment configuration file already exists"
    fi
}

# Verify installation
verify_installation() {
    print_info "Verifying installation..."
    
    # Check frontend
    if [[ -d "frontend/node_modules" ]]; then
        print_success "Frontend dependencies verified"
    else
        print_error "Frontend installation verification failed"
        exit 1
    fi
    
    # Check backend
    if [[ -d "backend/venv" ]]; then
        print_success "Backend virtual environment verified"
        
        # Test imports
        cd backend
        source venv/bin/activate
        $PYTHONCMD -c "import fastapi, uvicorn; print('FastAPI imports successful')" 2>/dev/null
        if [[ $? -eq 0 ]]; then
            print_success "Backend dependencies verified"
        else
            print_warning "Some backend dependencies may have issues"
        fi
        cd ..
    else
        print_error "Backend installation verification failed"
        exit 1
    fi
}

# Display next steps
show_next_steps() {
    echo
    print_success "🎉 Installation completed successfully!"
    echo
    echo -e "${GREEN}📋 Next Steps:${NC}"
    echo -e "   1. Configure API keys in ${BLUE}backend/config/.env${NC}"
    echo -e "   2. Start the application: ${BLUE}./start-application.sh${NC}"
    echo
    echo -e "${GREEN}🔑 API Keys Required:${NC}"
    echo -e "   • ${YELLOW}GEMINI_API_KEY${NC} - Get from Google AI Studio"
    echo -e "   • ${YELLOW}SAFE_BROWSING_API_KEY${NC} - Enable in Google Cloud Console"
    echo
    echo -e "${GREEN}📚 Documentation:${NC}"
    echo -e "   • Startup Guide: ${BLUE}STARTUP_GUIDE.md${NC}"
    echo -e "   • Integration: ${BLUE}frontend/INTEGRATION.md${NC}"
    echo -e "   • Safe Browsing Setup: ${BLUE}backend/docs/SAFE_BROWSING_SETUP.md${NC}"
    echo
}

# Main execution
main() {
    print_header
    
    # Pre-flight checks
    check_project_root
    check_nodejs
    check_python
    
    # Installation
    install_frontend
    install_backend
    setup_environment
    
    # Verification
    verify_installation
    
    # Show next steps
    show_next_steps
}

# Run main function
main "$@"