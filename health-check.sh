#!/bin/bash

# Health Check Script for Spot-Fake Application
# Validates frontend, backend, dependencies, and configurations

echo "🏥 Spot-Fake Application Health Check"
echo "====================================="
echo ""

# Initialize counters
CHECKS_PASSED=0
CHECKS_FAILED=0
WARNINGS=0

# Python command - explicitly use python3 for compatibility
PYTHONCMD=python3

# Pip command - explicitly use pip3 for compatibility
PIPCMD=pip3

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Helper functions
check_pass() {
    echo -e "✅ ${GREEN}$1${NC}"
    ((CHECKS_PASSED++))
}

check_fail() {
    echo -e "❌ ${RED}$1${NC}"
    ((CHECKS_FAILED++))
}

check_warn() {
    echo -e "⚠️  ${YELLOW}$1${NC}"
    ((WARNINGS++))
}

check_info() {
    echo -e "ℹ️  ${BLUE}$1${NC}"
}

# Get script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🔍 Checking System Dependencies..."
echo "--------------------------------"

# Check Node.js
if command -v node >/dev/null 2>&1; then
    NODE_VERSION=$(node --version)
    check_pass "Node.js installed: $NODE_VERSION"
else
    check_fail "Node.js not found. Please install Node.js"
fi

# Check npm
if command -v npm >/dev/null 2>&1; then
    NPM_VERSION=$(npm --version)
    check_pass "npm installed: $NPM_VERSION"
else
    check_fail "npm not found. Please install npm"
fi

# Check Python
if command -v $PYTHONCMD >/dev/null 2>&1; then
    PYTHON_VERSION=$($PYTHONCMD --version)
    check_pass "Python3 installed: $PYTHON_VERSION"
else
    check_fail "Python3 not found. Please install Python 3.13.0+"
fi

# Check pip3
if command -v $PIPCMD >/dev/null 2>&1; then
    PIP_VERSION=$($PIPCMD --version | cut -d' ' -f2)
    check_pass "pip3 installed: $PIP_VERSION"
else
    check_fail "pip3 not found. Please install pip3"
fi

echo ""
echo "📁 Checking Project Structure..."
echo "-------------------------------"

# Check project directories
REQUIRED_DIRS=("frontend" "backend" "config")
for dir in "${REQUIRED_DIRS[@]}"; do
    if [ -d "$SCRIPT_DIR/$dir" ]; then
        check_pass "Directory exists: $dir/"
    else
        check_fail "Missing directory: $dir/"
    fi
done

# Check key files
REQUIRED_FILES=(
    "frontend/package.json"
    "backend/requirements.txt"
    "config/.env.sample"
    "quick-start.sh"
    "quick-stop.sh"
    "install.sh"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$SCRIPT_DIR/$file" ]; then
        check_pass "File exists: $file"
    else
        check_fail "Missing file: $file"
    fi
done

echo ""
echo "🔧 Checking Frontend Dependencies..."
echo "-----------------------------------"

# Check if frontend dependencies are installed
if [ -f "$SCRIPT_DIR/frontend/package.json" ]; then
    cd "$SCRIPT_DIR/frontend"
    if [ -d "node_modules" ]; then
        check_pass "Frontend node_modules exists"
        
        # Check key dependencies
        FRONTEND_DEPS=("react" "vite" "tailwindcss")
        for dep in "${FRONTEND_DEPS[@]}"; do
            if [ -d "node_modules/$dep" ] || npm list "$dep" >/dev/null 2>&1; then
                check_pass "Frontend dependency: $dep"
            else
                check_fail "Missing frontend dependency: $dep"
            fi
        done
    else
        check_fail "Frontend dependencies not installed. Run: cd frontend && npm install"
    fi
    cd "$SCRIPT_DIR"
else
    check_fail "Frontend package.json not found"
fi

echo ""
echo "🐍 Checking Backend Dependencies..."
echo "----------------------------------"

# Check Python virtual environment
if [ -d "$SCRIPT_DIR/backend/venv" ] || [ -d "$SCRIPT_DIR/venv" ]; then
    check_pass "Python virtual environment exists"
    
    # Activate virtual environment and check dependencies
    if [ -f "$SCRIPT_DIR/backend/venv/bin/activate" ]; then
        source "$SCRIPT_DIR/backend/venv/bin/activate"
    elif [ -f "$SCRIPT_DIR/venv/bin/activate" ]; then
        source "$SCRIPT_DIR/venv/bin/activate"
    fi
    
    # Check key Python packages
    PYTHON_DEPS=("fastapi" "uvicorn" "python-whois" "dnspython" "google-api-python-client")
    for dep in "${PYTHON_DEPS[@]}"; do
        if $PIPCMD show "$dep" >/dev/null 2>&1; then
            check_pass "Python dependency: $dep"
        else
            check_fail "Missing Python dependency: $dep"
        fi
    done
    
    deactivate 2>/dev/null || true
else
    check_fail "Python virtual environment not found. Run: ./install.sh"
fi

echo ""
echo "⚙️  Checking Configuration..."
echo "----------------------------"

# Check environment files
if [ -f "$SCRIPT_DIR/config/.env" ]; then
    check_pass "Environment file exists: config/.env"
    
    # Check key environment variables
    ENV_VARS=("SAFE_BROWSING_API_KEY" "GEMINI_API_KEY")
    for var in "${ENV_VARS[@]}"; do
        if grep -q "^$var=" "$SCRIPT_DIR/config/.env" 2>/dev/null; then
            VALUE=$(grep "^$var=" "$SCRIPT_DIR/config/.env" | cut -d'=' -f2)
            if [ -n "$VALUE" ] && [ "$VALUE" != "your_api_key_here" ]; then
                check_pass "Environment variable configured: $var"
            else
                check_warn "Environment variable needs value: $var"
            fi
        else
            check_warn "Environment variable missing: $var"
        fi
    done
else
    check_warn "Environment file not found: config/.env (copy from .env.sample)"
fi

echo ""
echo "🌐 Checking Service Availability..."
echo "----------------------------------"

# Check if ports are available or services are running
check_port() {
    local port=$1
    local service=$2
    
    if lsof -ti :$port >/dev/null 2>&1; then
        # Check if it's responding
        if curl -s "http://localhost:$port" >/dev/null 2>&1 || curl -s "http://localhost:$port/health" >/dev/null 2>&1; then
            check_pass "$service running and responsive on port $port"
        else
            check_warn "$service running on port $port but not responsive"
        fi
    else
        check_info "$service not running on port $port (use ./quick-start.sh to start)"
    fi
}

check_port 8000 "Backend API"
check_port 5173 "Frontend Dev Server"

echo ""
echo "🔍 API Health Check..."
echo "---------------------"

# Check backend API health if running
if lsof -ti :8000 >/dev/null 2>&1; then
    if curl -s "http://localhost:8000/health" >/dev/null 2>&1; then
        check_pass "Backend /health endpoint responding"
        
        # Check API status endpoint
        if curl -s "http://localhost:8000/api-status" >/dev/null 2>&1; then
            check_pass "Backend /api-status endpoint responding"
        else
            check_warn "Backend /api-status endpoint not responding"
        fi
    else
        check_fail "Backend /health endpoint not responding"
    fi
else
    check_info "Backend not running - cannot check API health"
fi

echo ""
echo "📊 Health Check Summary"
echo "======================"
echo ""

# Calculate total checks
TOTAL_CHECKS=$((CHECKS_PASSED + CHECKS_FAILED))

# Determine overall health status
if [ $CHECKS_FAILED -eq 0 ]; then
    if [ $WARNINGS -eq 0 ]; then
        HEALTH_STATUS="🟢 HEALTHY"
        STATUS_COLOR=$GREEN
    else
        HEALTH_STATUS="🟡 HEALTHY (with warnings)"
        STATUS_COLOR=$YELLOW
    fi
    EXIT_CODE=0
else
    HEALTH_STATUS="🔴 UNHEALTHY"
    STATUS_COLOR=$RED
    EXIT_CODE=1
fi

echo -e "Overall Status: ${STATUS_COLOR}${HEALTH_STATUS}${NC}"
echo ""
echo "Results:"
echo "  ✅ Checks Passed: $CHECKS_PASSED"
echo "  ❌ Checks Failed: $CHECKS_FAILED"
echo "  ⚠️  Warnings: $WARNINGS"
echo ""

if [ $CHECKS_FAILED -gt 0 ]; then
    echo "🔧 Recommended Actions:"
    echo "  1. Run ./install.sh to install missing dependencies"
    echo "  2. Copy config/.env.sample to config/.env and configure API keys"
    echo "  3. Run ./quick-start.sh to start the application"
    echo "  4. Check the error messages above for specific issues"
    echo ""
fi

if [ $WARNINGS -gt 0 ]; then
    echo "💡 Optimization Suggestions:"
    echo "  1. Configure missing environment variables in config/.env"
    echo "  2. Ensure all API keys are properly set"
    echo "  3. Review the warning messages above"
    echo ""
fi

echo "📖 Useful Commands:"
echo "  ./install.sh        - Install dependencies"
echo "  ./quick-start.sh     - Start application"
echo "  ./quick-stop.sh      - Stop application"
echo "  ./quick-restart.sh   - Restart application"
echo "  ./health-check.sh    - Run this health check"
echo ""

exit $EXIT_CODE