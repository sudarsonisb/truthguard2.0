# Spot-Fake Application Startup Scripts

**Author:** Sudarson Roy Pratihar

This directory contains startup scripts to easily launch the complete Spot-Fake URL Safety Analyzer application with both frontend and backend servers.

## 📁 **Script Separation:**
- **`install.sh`** - One-time dependency installation
- **`start-application.sh`** - Application startup (Linux/macOS)
- **`start-application.bat`** - Application startup (Windows)  
- **`quick-start.sh`** - Lightweight developer startup

## 🚀 Quick Start

### Step 1: Install Dependencies (One Time Setup)
```bash
# Install all dependencies
./install.sh
```

### Step 2: Start Application
```bash
# Linux/macOS - Full startup script
./start-application.sh

# Linux/macOS - Quick development
./quick-start.sh

# Windows
start-application.bat
```

### Manual Startup (Alternative)
```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate  # Activate virtual environment
python -m uvicorn spot_fake_backend.api.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 - Frontend  
cd frontend
npm run dev
```

## 📋 Script Features

### `install.sh`
**One-time setup script for dependencies:**

✅ **System Checks:**
- Verifies Node.js and Python installation
- Validates Python 3.13.0+ compatibility
- Checks project directory structure

✅ **Dependency Installation:**
- Installs frontend dependencies (`npm install`)
- Creates Python virtual environment
- Installs backend dependencies from `requirements.txt`
- Upgrades pip to latest version

✅ **Environment Setup:**
- Creates `.env` from `.env.sample` template
- Validates installation completeness
- Provides next steps guidance

### `start-application.sh` / `start-application.bat`
**Application startup script (dependencies must be pre-installed):**

✅ **Pre-flight Checks:**
- Verifies dependencies are installed
- Validates environment configuration
- Checks for API key setup

✅ **Smart Port Management:**
- Detects and clears occupied ports (8000, 5173)
- Prevents port conflicts

✅ **Server Management:**
- Starts backend with proper uvicorn configuration
- Launches frontend with Vite development server
- Health checks for both servers
- Graceful shutdown on Ctrl+C

✅ **Monitoring & Logging:**
- Colored console output
- Separate log files (`backend.log`, `frontend.log`)
- Process ID tracking
- Detailed status information

### `quick-start.sh`
**Lightweight startup for developers:**
- Fast startup assuming dependencies installed
- Simple process management
- Ideal for rapid development cycles

## 🌐 Application URLs

Once started, access the application at:

- **Frontend Interface:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

## 🔧 Available Features

### Analysis Modes
- **⚡ Smart Shield:** Ultra-fast analysis (<1s) with caching
- **🔍 Insight Shield:** Deep analysis (10-30s) with WHOIS, DNS, SSL
- **🛡️ Safe Browsing:** Google threat detection integration
- **🤖 Pro Add-on:** AI-powered explanations with Gemini 2.5 Pro

### User Interfaces
- **Simple Integration:** Direct API testing with health monitoring
- **Wizard Interface:** 4-step guided analysis process
- **Batch Processing:** Multiple URL analysis capabilities
- **Real-time Updates:** WebSocket progress tracking

## 🛠️ Prerequisites

### System Requirements
- **Node.js** 16.0+ (for frontend)
- **Python** 3.13.0+ (for backend compatibility)
- **npm** (Node package manager)
- **Git** (for version control)

### API Keys (Optional but Recommended)
- **Gemini API Key:** For AI-powered analysis
- **Safe Browsing API Key:** For Google threat detection

## ⚙️ Configuration

### Environment Setup
1. Copy environment template:
   ```bash
   cp backend/config/.env.sample backend/config/.env
   ```

2. Configure API keys in `backend/config/.env`:
   ```bash
   GEMINI_API_KEY=your_gemini_api_key_here
   SAFE_BROWSING_API_KEY=your_safe_browsing_api_key_here
   ```

### API Key Setup
- **Gemini API:** Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
- **Safe Browsing API:** Enable in [Google Cloud Console](https://console.cloud.google.com/apis/library/safebrowsing.googleapis.com)

## 🐛 Troubleshooting

### Common Issues

**Port Already in Use:**
```bash
# Find process using port
lsof -i :8000  # Backend
lsof -i :5173  # Frontend

# Kill process
kill -9 <PID>
```

**Backend Startup Fails:**
- Check `backend.log` for detailed errors
- Verify Python virtual environment
- Ensure requirements.txt dependencies are installed
- Validate API keys in `.env` file

**Frontend Startup Fails:**
- Check `frontend.log` for detailed errors
- Run `npm install` in frontend directory
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and reinstall

**API Connection Issues:**
- Verify backend is running on port 8000
- Check CORS configuration in backend
- Ensure no firewall blocking connections

### Log Files
- **Backend:** `backend.log`
- **Frontend:** `frontend.log`
- **Console:** Real-time colored output

### Debug Mode
Enable verbose logging by setting environment variables:
```bash
export DEBUG=true
export LOG_LEVEL=DEBUG
```

## 🚦 Process Management

### Starting Servers
```bash
./start-application.sh    # Full script
./quick-start.sh          # Quick script
```

### Stopping Servers
- **Ctrl+C** in script terminal (graceful shutdown)
- **Kill processes:** `kill <BACKEND_PID> <FRONTEND_PID>`
- **Force stop:** Scripts handle cleanup automatically

### Checking Status
```bash
# Check if servers are running
curl http://localhost:8000/health  # Backend
curl http://localhost:5173         # Frontend

# View running processes
ps aux | grep uvicorn              # Backend process
ps aux | grep vite                 # Frontend process
```

## 📊 Performance Notes

- **Smart Shield:** Optimized for <1s response time
- **Insight Shield:** Comprehensive analysis (10-30s typical)
- **Caching:** 5-minute TTL for improved performance
- **Concurrent Processing:** Parallel DNS, SSL, WHOIS, Safe Browsing checks

## 🔒 Security Considerations

### Development Mode
- CORS allows all origins (`*`)
- Debug logging may expose sensitive data
- API keys stored in plaintext `.env` files

### Production Deployment
- Configure specific CORS origins
- Use environment variable injection
- Enable HTTPS/TLS
- Implement rate limiting
- Set up proper logging and monitoring

## 📖 Additional Resources

- **Integration Documentation:** `frontend/INTEGRATION.md`
- **Backend Setup Guide:** `backend/docs/SAFE_BROWSING_SETUP.md`
- **API Documentation:** Available at `/docs` endpoint
- **Frontend Structure:** `frontend/FRONTEND_STRUCTURE.md`

## 🤝 Development Workflow

1. **Initial Setup:** Run full startup script once
2. **Development:** Use quick-start for rapid iterations
3. **Testing:** Access simple integration interface
4. **Production:** Configure environment for deployment

---

**Need Help?** Check the troubleshooting section or review the comprehensive logs for detailed error information.