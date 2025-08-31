@echo off
REM Spot-Fake Application Startup Script (Windows)
REM Author: Sudarson Roy Pratihar
REM
REM This script starts both the FastAPI backend and React frontend servers
REM for the complete Spot-Fake URL safety analyzer application on Windows.

title Spot-Fake Application Startup

echo ===================================================
echo 🚀 Spot-Fake Application Startup (Windows)
echo    URL Safety Analyzer with AI Integration
echo    Author: Sudarson Roy Pratihar
echo ===================================================
echo.

REM Check if we're in the correct directory
if not exist "frontend" (
    if not exist "backend" (
        echo ❌ Please run this script from the project root directory
        echo Expected structure: PROJECT_ROOT\frontend and PROJECT_ROOT\backend
        pause
        exit /b 1
    )
)
echo ✅ Project root directory verified

REM Check if Node.js is installed
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Node.js is not installed. Please install Node.js from https://nodejs.org/
    pause
    exit /b 1
)
echo ✅ Node.js found

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    where py >nul 2>nul
    if %ERRORLEVEL% NEQ 0 (
        echo ❌ Python is not installed. Please install Python 3.13.0 or later
        pause
        exit /b 1
    ) else (
        set PYTHON_CMD=py
    )
) else (
    set PYTHON_CMD=python
)
echo ✅ Python found

REM Setup Frontend
echo ℹ️  Setting up frontend dependencies...
cd frontend
if not exist "node_modules" (
    echo Installing frontend dependencies...
    call npm install
    if %ERRORLEVEL% NEQ 0 (
        echo ❌ Failed to install frontend dependencies
        pause
        exit /b 1
    )
) else (
    echo Frontend dependencies already installed
)
echo ✅ Frontend setup complete
cd ..

REM Setup Backend
echo ℹ️  Setting up backend dependencies...
cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    if not exist ".venv" (
        echo Creating Python virtual environment...
        %PYTHON_CMD% -m venv venv
    )
)

REM Activate virtual environment
if exist "venv" (
    call venv\Scripts\activate.bat
) else if exist ".venv" (
    call .venv\Scripts\activate.bat
)

REM Install dependencies
if exist "config\requirements.txt" (
    echo Installing backend dependencies...
    pip install -r config\requirements.txt
    if %ERRORLEVEL% NEQ 0 (
        echo ❌ Failed to install backend dependencies
        pause
        exit /b 1
    )
) else (
    echo ⚠️  requirements.txt not found in config\ directory
)
echo ✅ Backend setup complete
cd ..

REM Check configuration
echo ℹ️  Checking backend configuration...
if exist "backend\config\.env" (
    echo ✅ Environment configuration file found
) else (
    echo ⚠️  Environment configuration file not found
    echo Copy backend\config\.env.sample to backend\config\.env and configure API keys
)

echo.
echo 🚀 Starting servers...
echo.

REM Start Backend Server
echo Starting FastAPI backend server...
cd backend
if exist "venv" (
    call venv\Scripts\activate.bat
) else if exist ".venv" (
    call .venv\Scripts\activate.bat
)

start "Spot-Fake Backend" cmd /k "%PYTHON_CMD% -m uvicorn spot_fake_backend.api.main:app --host 0.0.0.0 --port 8000 --reload"
cd ..

REM Wait for backend to start
echo Waiting for backend to start...
timeout /t 8 /nobreak >nul

REM Start Frontend Server
echo Starting React frontend development server...
cd frontend
start "Spot-Fake Frontend" cmd /k "npm run dev"
cd ..

REM Wait for frontend to start
echo Waiting for frontend to start...
timeout /t 10 /nobreak >nul

echo.
echo ✅ 🎉 Spot-Fake Application Started Successfully!
echo.
echo 📍 Access URLs:
echo    Frontend:  http://localhost:5173
echo    Backend:   http://localhost:8000
echo    API Docs:  http://localhost:8000/docs
echo.
echo 🔧 Available Features:
echo    ⚡ Smart Shield    - Ultra-fast analysis (^<1s^)
echo    🔍 Insight Shield  - Deep analysis (10-30s)
echo    🛡️  Safe Browsing   - Google threat detection
echo    🤖 Pro Add-on     - AI-powered explanations
echo.
echo ⏹️  To stop the application:
echo    Close the backend and frontend terminal windows
echo.
echo Press any key to exit this startup script...
pause >nul