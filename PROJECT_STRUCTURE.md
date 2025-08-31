# Spot-Fake Project Structure
**Author: Sudarson Roy Pratihar**

This document provides a comprehensive overview of the entire spot-fake project structure, including both frontend and backend components.

> **Privacy Note**: Throughout this documentation, `PROJECT_ROOT` represents the base directory of the spot-fake project on your system. Replace this placeholder with your actual project path when following setup instructions.

## 🏗️ Overall Architecture

The spot-fake project follows a **client-server architecture** with:
- **Frontend**: React-based web application for user interaction
- **Backend**: FastAPI-based Python service for URL safety analysis
- **AI Integration**: Google Gemini 2.5 Pro for advanced threat detection

## 📁 Root Directory Structure

```
PROJECT_ROOT/spot-fake/
├── frontend/                       # React frontend application
│   ├── src/                        # Frontend source code
│   │   ├── components/             # Reusable UI components
│   │   ├── pages/                  # Page components
│   │   ├── api/                    # API integration layer
│   │   ├── App.jsx                 # Main application component
│   │   ├── main.jsx                # Application entry point
│   │   └── index.css               # Global styles
│   ├── index.html                  # HTML template
│   ├── package.json                # Frontend dependencies
│   ├── vite.config.js              # Vite build configuration
│   ├── tailwind.config.js          # Tailwind CSS configuration
│   └── postcss.config.js           # PostCSS configuration
├── backend/                        # Python FastAPI backend
│   ├── src/spot_fake_backend/      # Main backend package
│   │   ├── api/                    # FastAPI endpoints
│   │   ├── core/                   # Business logic
│   │   ├── models/                 # Data models
│   │   └── utils/                  # Utilities and configuration
│   ├── docs/                       # Backend documentation
│   ├── tests/                      # Unit tests
│   ├── scripts/                    # Development scripts
│   ├── config/                     # Configuration files
│   ├── setup.py                    # Package setup
│   └── pyproject.toml              # Modern package configuration
├── .gitignore                      # Git ignore rules
├── package.json                    # Root package configuration
└── PROJECT_STRUCTURE.md           # This file
```

## 🎨 Frontend Structure (React + Vite)

### Technology Stack
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS + PostCSS
- **Package Manager**: npm

### Directory Breakdown

```
frontend/
├── src/
│   ├── components/                 # Reusable UI Components
│   │   ├── ui/                     # Basic UI elements (buttons, inputs, cards)
│   │   ├── ScanWizard/             # Scanning workflow components
│   │   ├── Results/                # Results display components
│   │   ├── Comparison/             # Comparison view components
│   │   └── Layout/                 # Layout and navigation components
│   ├── pages/                      # Main page components
│   │   ├── Home.jsx                # Landing page
│   │   ├── Scanner.jsx             # Main scanning interface
│   │   ├── Results.jsx             # Results display page
│   │   └── Comparison.jsx          # Results comparison page
│   ├── api/                        # Backend API integration
│   │   ├── scanApi.js              # Scan API calls
│   │   ├── config.js               # API configuration
│   │   └── utils.js                # API utilities
│   ├── hooks/                      # Custom React hooks
│   ├── utils/                      # Frontend utilities
│   ├── App.jsx                     # Main application component
│   ├── main.jsx                    # React entry point
│   └── index.css                   # Global styles and Tailwind imports
├── public/                         # Static assets
├── index.html                      # HTML template
└── config files                    # Vite, Tailwind, PostCSS configuration
```

### Component Architecture
- **Atomic Design**: Components organized by complexity (atoms → molecules → organisms)
- **Feature-Based**: Components grouped by functionality
- **Reusable**: Modular components for consistency

## 🔧 Backend Structure (FastAPI + Python)

### Technology Stack
- **Framework**: FastAPI
- **Language**: Python 3.13.0
- **AI Integration**: Google Gemini 2.5 Pro
- **Package Management**: pip + pyproject.toml

### Package Structure

```
backend/src/spot_fake_backend/
├── api/                            # FastAPI Application Layer
│   ├── __init__.py
│   ├── main.py                     # Main FastAPI app with modern endpoints
│   ├── legacy.py                   # Legacy compatibility endpoints
│   └── websocket.py                # WebSocket endpoints for real-time updates
├── core/                           # Business Logic Layer
│   ├── __init__.py
│   ├── analyzer.py                 # URLAnalyzer class - main analysis engine
│   └── scan_logic.py               # Legacy scan logic
├── models/                         # Data Models Layer
│   ├── __init__.py
│   ├── requests.py                 # Pydantic request schemas
│   └── responses.py                # Pydantic response schemas
└── utils/                          # Utilities Layer
    ├── __init__.py
    └── config.py                   # Configuration management
```

### Supporting Directories

```
backend/
├── docs/                           # Comprehensive Documentation
│   ├── API_DOCUMENTATION.md        # Complete API reference
│   ├── ENVIRONMENT_SETUP.md        # Setup and installation guide
│   ├── GEMINI_SETUP.md            # AI service configuration
│   ├── BUG_FIX_LOG.md             # Bug tracking and fixes
│   ├── PROJECT_STRUCTURE.md       # Backend-specific structure
│   └── README.md                   # Main backend documentation
├── tests/                          # Test Suite
│   ├── __init__.py
│   └── test_api.py                 # API endpoint tests
├── scripts/                        # Development Scripts
│   └── start_server.py             # Server startup script
└── config/                         # Configuration Management
    ├── .env.sample                 # Environment template
    ├── .env                        # Environment variables (gitignored)
    └── requirements.txt            # Python dependencies
```

## 🔗 Integration Architecture

### Frontend ↔ Backend Communication
```
Frontend (React)
    ↓ HTTP/WebSocket
API Layer (FastAPI)
    ↓ Function calls
Core Layer (Business Logic)
    ↓ HTTP requests
External APIs (Gemini 2.5 Pro)
```

### API Endpoints Integration
- **REST API**: `/analyze`, `/batch-analyze`, `/scan` (legacy)
- **WebSocket**: `/ws/progress` for real-time updates
- **Health Checks**: `/health`, `/api-status`

### Data Flow
1. **User Input**: Frontend captures URL input
2. **API Request**: Frontend sends request to backend
3. **Analysis**: Backend processes URL through multiple analysis layers
4. **AI Processing**: Gemini 2.5 Pro provides advanced threat analysis
5. **Response**: Results returned to frontend
6. **Display**: Frontend renders analysis results

## 🛠️ Development Workflow

### Frontend Development
```bash
cd PROJECT_ROOT/frontend/
npm install                    # Install dependencies
npm run dev                   # Start development server
npm run build                 # Build for production
npm run preview               # Preview production build
```

### Backend Development
```bash
cd PROJECT_ROOT/backend/
pip install -e .              # Install in development mode
python scripts/start_server.py # Start development server
python -m pytest tests/       # Run tests
```

### Full Stack Development
```bash
# Terminal 1 - Backend
cd PROJECT_ROOT/backend && python scripts/start_server.py

# Terminal 2 - Frontend
cd PROJECT_ROOT/frontend && npm run dev
```

## 📦 Package Management

### Frontend Dependencies
- **Runtime**: React, React DOM
- **Development**: Vite, Tailwind CSS, PostCSS
- **Linting**: ESLint (optional)

### Backend Dependencies
- **Core**: FastAPI, Uvicorn, Pydantic
- **AI**: Google Generative AI SDK
- **Utils**: python-dotenv, aiohttp
- **Development**: pytest, black, flake8

## 🔒 Configuration Management

### Environment Variables
```bash
# Backend (.env)
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-pro
GEMINI_BASE_URL=https://generativelanguage.googleapis.com/v1beta
DEBUG_MODE=true
CORS_ORIGINS=http://localhost:5173

# Frontend (via Vite)
VITE_API_BASE_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000
```

### Configuration Files
- **Backend**: `config/.env`, `config/requirements.txt`
- **Frontend**: `package.json`, `vite.config.js`, `tailwind.config.js`
- **Root**: `.gitignore`, `package.json`

## 🚀 Deployment Architecture

### Development
- **Frontend**: Vite dev server (localhost:5173)
- **Backend**: Uvicorn dev server (localhost:8000)

### Production (Recommended)
- **Frontend**: Static build served by CDN/Nginx
- **Backend**: FastAPI with Gunicorn/Uvicorn workers
- **Database**: PostgreSQL (future enhancement)
- **Caching**: Redis (future enhancement)

## 📚 Documentation Structure

### Root Level
- `PROJECT_STRUCTURE.md` - Overall project structure (this file)
- `README.md` - Project overview and quick start

### Backend Documentation (`backend/docs/`)
- `API_DOCUMENTATION.md` - Complete API reference
- `ENVIRONMENT_SETUP.md` - Setup and installation
- `GEMINI_SETUP.md` - AI service configuration
- `PROJECT_STRUCTURE.md` - Backend-specific structure
- `BUG_FIX_LOG.md` - Bug tracking and fixes
- `TESTING.md` - Testing overview and workflow
- `ACCURACY_TESTING.md` - Accuracy evaluation guide
- `TESTING_SCRIPTS.md` - Testing tools documentation

### Frontend Documentation
- Component documentation in respective files
- API integration docs in `frontend/src/api/`

## 🧪 Testing Strategy

### Frontend Testing
- **Unit Tests**: Component testing with React Testing Library
- **Integration Tests**: API integration testing
- **E2E Tests**: Cypress for user workflow testing

### Backend Testing
- **Unit Tests**: Individual function testing
- **Integration Tests**: API endpoint testing
- **Load Tests**: Performance and scalability testing

## 🔄 Version Control Strategy

### Git Structure
```
main                    # Production-ready code
├── develop            # Development integration
├── feature/*          # Feature development
├── hotfix/*           # Emergency fixes
└── release/*          # Release preparation
```

### Commit Convention
```
feat: add new analysis endpoint
fix: resolve CORS configuration issue
docs: update API documentation
test: add unit tests for analyzer
refactor: reorganize component structure
```

## 🎯 Future Enhancements

### Planned Features
- **Database Integration**: PostgreSQL for scan history
- **User Authentication**: JWT-based user management
- **Rate Limiting**: API request throttling
- **Caching**: Redis for improved performance
- **Monitoring**: Application performance monitoring

### Architecture Evolution
- **Microservices**: Split into smaller services
- **Container Deployment**: Docker containerization
- **CI/CD Pipeline**: Automated testing and deployment
- **API Gateway**: Centralized API management

---

**Last Updated**: 2025-08-31  
**Maintained By**: Sudarson Roy Pratihar  
**Project Version**: 1.0.0