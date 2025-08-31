# Spot-Fake: URL Safety Analyzer

A comprehensive web application for detecting fake content and analyzing URL safety using advanced AI and security analysis techniques.

## 🎯 Overview

Spot-Fake is a powerful URL safety analyzer that combines multiple detection techniques to identify potentially harmful, fake, or suspicious websites. It offers both ultra-fast analysis (Smart Shield) and comprehensive deep analysis (Insight Shield) with optional AI-powered explanations.

## ✨ Features

### Core Analysis Modes
- **⚡ Smart Shield**: Ultra-fast analysis (<1s) with caching and rule-based detection
- **🔍 Insight Shield**: Deep analysis (10-30s) with comprehensive security checks
- **🤖 Pro Add-on**: GenAI reasoning with Gemini 2.5 Pro for advanced threat analysis

### Detection Capabilities
- Google Safe Browsing API integration
- DNS and WHOIS analysis
- SSL certificate validation
- Domain reputation checking
- Pattern-based threat detection
- Real-time threat intelligence

### User Interfaces
- **Wizard Interface**: 4-step guided scanning process
- **Simple Integration**: Direct API testing interface
- **Real-time Updates**: WebSocket support for live progress tracking

## 🏗️ Architecture

### Technology Stack
- **Frontend**: React + Vite + Tailwind CSS
- **Backend**: FastAPI + Python 3.13.0
- **APIs**: Google Safe Browsing v4, Gemini 2.5 Pro
- **Caching**: In-memory with 5-minute TTL

### Project Structure
```
PROJECT_ROOT/
├── frontend/                 # React application
│   ├── src/
│   │   ├── api/             # API client (scanApi.js)
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Main application pages
│   │   └── App.jsx          # Application entry point
│   └── package.json
├── backend/                 # FastAPI application
│   ├── src/spot_fake_backend/
│   │   ├── api/            # API endpoints
│   │   ├── core/           # Core business logic
│   │   ├── models/         # Data models
│   │   └── utils/          # Utility functions
│   ├── requirements.txt
│   └── venv/               # Python virtual environment
├── config/                 # Configuration files
│   ├── .env                # Environment variables
│   └── .env.sample         # Environment template
├── docs/                   # Documentation
├── tests/                  # Test files
└── scripts/                # Development scripts
```

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ and npm
- Python 3.13.0+
- Google Safe Browsing API key (optional)
- Gemini API key (optional for Pro features)

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd spot-fake

# Install dependencies and setup environment
./install.sh

# Configure environment variables
cp config/.env.sample config/.env
# Edit config/.env with your API keys
```

### Development
```bash
# Start both frontend and backend
./quick-start.sh

# Check application health
./health-check.sh

# Stop services
./quick-stop.sh

# Restart services
./quick-restart.sh
```

### Access Points
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 🔧 Configuration

### Environment Variables
Create `config/.env` with the following variables:

```bash
# Google Safe Browsing API
SAFE_BROWSING_API_KEY=your_safe_browsing_api_key
SAFE_BROWSING_BASE_URL=https://safebrowsing.googleapis.com

# Gemini AI (for Pro Add-on)
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-pro

# Application Settings
DEBUG=True
LOG_LEVEL=INFO
CACHE_TTL=300
```

### API Keys Setup
1. **Google Safe Browsing API**:
   - Visit [Google Cloud Console](https://console.cloud.google.com/)
   - Enable Safe Browsing API
   - Create credentials and copy API key

2. **Gemini API**:
   - Visit [Google AI Studio](https://aistudio.google.com/)
   - Generate API key for Gemini 2.5 Pro

## 📖 API Documentation

### Core Endpoints

#### Smart Shield Analysis
```http
POST /smart-shield
Content-Type: application/json

{
  "url": "https://example.com",
  "context": "Optional context information"
}
```

#### Comprehensive Analysis
```http
POST /comprehensive-analyze
Content-Type: application/json

{
  "url": "https://example.com",
  "context": "Optional context information",
  "pro_addon": false
}
```

#### Safe Browsing Check
```http
POST /safe-browsing-check
Content-Type: application/json

{
  "url": "https://example.com"
}
```

#### Health Check
```http
GET /health
```

#### API Status
```http
GET /api-status
```

### Response Format
```json
{
  "url": "https://example.com",
  "overall_safety_rating": "SAFE",
  "risk_level": "LOW",
  "confidence_level": 0.95,
  "analysis_steps": [
    {
      "step": "Safe Browsing Check",
      "status": "completed",
      "result": "No threats detected"
    }
  ],
  "security_indicators": {
    "ssl_valid": true,
    "domain_age": 365,
    "reputation_score": 8.5
  },
  "recommendations": [
    "The website appears to be safe for browsing"
  ],
  "metadata": {
    "analysis_time": 0.15,
    "cache_hit": false,
    "api_version": "1.0"
  }
}
```

## 🧪 Testing

### Health Check
```bash
./health-check.sh
```

### Manual Testing
1. Start the application: `./quick-start.sh`
2. Open http://localhost:5173
3. Test with known URLs:
   - Safe: `https://google.com`
   - Malware test: `http://malware.testing.google.test/testing/malware/`

### API Testing
Use the Simple Integration interface at http://localhost:5173 or test directly with curl:

```bash
# Test Smart Shield
curl -X POST http://localhost:8000/smart-shield \
  -H "Content-Type: application/json" \
  -d '{"url": "https://google.com"}'

# Test health endpoint
curl http://localhost:8000/health
```

## 🛠️ Development

### Development Scripts
- `./install.sh` - One-time setup and dependency installation
- `./quick-start.sh` - Start both frontend and backend
- `./quick-stop.sh` - Stop all services
- `./quick-restart.sh` - Restart application
- `./health-check.sh` - Comprehensive health validation

### Project Standards
- **Python**: Follow PEP 8 standards
- **JavaScript**: Use ESLint and Prettier
- **API**: RESTful design with OpenAPI documentation
- **Testing**: Unit tests with pytest (backend) and Jest (frontend)

### Adding New Features
1. Create feature branch from main
2. Implement backend changes in `backend/src/spot_fake_backend/`
3. Update frontend components in `frontend/src/`
4. Add tests and documentation
5. Run health check to validate
6. Submit pull request

## 🔒 Security

### Best Practices
- API keys stored in environment variables
- CORS properly configured
- Input validation on all endpoints
- Rate limiting implemented
- Secure headers enabled

### Privacy
- No user data stored permanently
- Analysis results not logged
- API keys encrypted at rest
- GDPR compliant processing

## 📊 Performance

### Response Times
- **Smart Shield**: <1s (cache: ~0.05s, fresh: ~0.3-0.8s)
- **Insight Shield**: 10-30s
- **Safe Browsing API**: ~0.13-0.21s
- **Cache Hits**: ~0.003s

### Optimization
- In-memory caching with 5-minute TTL
- Parallel processing for comprehensive analysis
- Async API calls
- WebSocket for real-time updates

## 🆘 Troubleshooting

### Common Issues

#### ModuleNotFoundError
```bash
# Fix Python path issues
export PYTHONPATH="${PWD}/src:${PYTHONPATH}"
source backend/venv/bin/activate
```

#### Port Already in Use
```bash
# Stop existing services
./quick-stop.sh
# Or manually kill processes
lsof -ti :8000 | xargs kill -9
lsof -ti :5173 | xargs kill -9
```

#### API Keys Not Working
1. Verify keys in `config/.env`
2. Check API quotas and billing
3. Validate key permissions
4. Test with health check endpoint

#### Frontend Not Loading
1. Check if backend is running: `curl http://localhost:8000/health`
2. Verify frontend dependencies: `cd frontend && npm install`
3. Check console for errors
4. Ensure CORS is configured

### Health Check
Run `./health-check.sh` for comprehensive system validation.

## 📈 Monitoring

### Health Endpoints
- `/health` - Basic service health
- `/api-status` - Detailed API status including external dependencies

### Metrics
- Response times
- Cache hit rates
- API usage
- Error rates

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes following project standards
4. Add tests and documentation
5. Run health check
6. Submit pull request

## 📄 License

[License information]

## 🆘 Support

- **Documentation**: Check `/docs` directory
- **Health Check**: Run `./health-check.sh`
- **API Docs**: Visit http://localhost:8000/docs
- **Issues**: Report on GitHub issues page

---

**Built with ❤️ for digital safety and authenticity**