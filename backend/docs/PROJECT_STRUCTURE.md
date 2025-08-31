# Backend Project Structure
**Author: Sudarson Roy Pratihar**

This document describes the organized project structure for the FastAPI URL Safety Analyzer backend.

## 📁 Directory Structure

```
backend/
├── src/spot_fake_backend/          # Source code package
│   ├── __init__.py                 # Package initialization
│   ├── api/                        # API layer
│   │   ├── __init__.py
│   │   ├── main.py                 # Main FastAPI application
│   │   ├── legacy.py               # Legacy scan endpoint
│   │   └── websocket.py            # WebSocket endpoints
│   ├── core/                       # Business logic
│   │   ├── __init__.py
│   │   ├── analyzer.py             # URL analyzer engine
│   │   └── scan_logic.py           # Legacy scan logic
│   ├── models/                     # Data models
│   │   ├── __init__.py
│   │   ├── requests.py             # Request schemas
│   │   └── responses.py            # Response schemas
│   └── utils/                      # Utilities and helpers
│       ├── __init__.py
│       └── config.py               # Configuration management
├── tests/                          # Test suite
│   ├── __init__.py
│   └── test_api.py                 # API tests
├── scripts/                        # Development scripts
│   └── start_server.py             # Server startup script
├── config/                         # Configuration files
│   ├── .env.sample                 # Sample environment file
│   ├── .env                        # Environment variables (gitignored)
│   └── requirements.txt            # Python dependencies
├── docs/                           # Documentation
│   ├── README.md                   # Main documentation
│   ├── API_DOCUMENTATION.md        # API reference
│   ├── ENVIRONMENT_SETUP.md        # Setup guide
│   ├── GEMINI_SETUP.md            # Gemini configuration
│   ├── BUG_FIX_LOG.md             # Bug tracking
│   └── PROJECT_STRUCTURE.md       # This file
├── setup.py                        # Package setup (legacy)
├── pyproject.toml                  # Modern package configuration
└── .gitignore                      # Git ignore rules
```

## 🏗️ Architecture Overview

### Layer Separation
- **API Layer** (`src/spot_fake_backend/api/`): FastAPI routes and request handling
- **Core Layer** (`src/spot_fake_backend/core/`): Business logic and analysis engines
- **Models Layer** (`src/spot_fake_backend/models/`): Data validation and schemas
- **Utils Layer** (`src/spot_fake_backend/utils/`): Configuration and helpers

### Package Structure
- **Namespace Package**: `spot_fake_backend` as the main package
- **Modular Design**: Clear separation of concerns
- **Import Structure**: Relative imports within package
- **Entry Points**: Defined in `pyproject.toml`

## 📦 Module Descriptions

### API Modules

#### `main.py` - Main FastAPI Application
- Primary URL analysis endpoints (`/analyze`, `/comprehensive-analyze`)
- Batch processing endpoint (`/batch-analyze`)
- Health and status endpoints (`/health`, `/api-status`)
- Gemini 2.5 Pro integration

#### `legacy.py` - Legacy Compatibility
- Backward-compatible scan endpoint (`/scan`)
- Original request/response format
- Bridge to legacy frontend integration

#### `websocket.py` - Real-time Communication
- WebSocket progress tracking (`/ws/progress`)
- Real-time scan status updates
- Frontend progress integration

### Core Modules

#### `analyzer.py` - URL Analysis Engine
- `URLAnalyzer` class with comprehensive analysis methods
- Pattern detection and URL structure parsing
- HTTP/DNS/SSL analysis capabilities
- Gemini 2.5 Pro AI integration
- Threat intelligence processing

#### `scan_logic.py` - Legacy Scan Logic
- Original scanning algorithm
- Backward compatibility functions
- Score calculation and risk assessment

### Model Modules

#### `requests.py` - Request Schemas
- `URLAnalysisRequest`: Modern analysis requests
- `ScanRequest`: Legacy scan requests
- Pydantic validation and documentation

#### `responses.py` - Response Schemas
- `URLAnalysisResponse`: Comprehensive analysis results
- `StepResult`: Individual analysis step data
- `SecurityIndicator`: Security concern details

### Utils Modules

#### `config.py` - Configuration Management
- `GeminiConfig`: AI service configuration
- `AppConfig`: Application settings
- Environment variable handling
- Default value management

## 🔧 Development Workflow

### Installation
```bash
# Install in development mode
pip install -e .

# Install with development dependencies
pip install -e ".[dev]"
```

### Running the Application
```bash
# Using the startup script
python scripts/start_server.py

# Using uvicorn directly
uvicorn spot_fake_backend.api.main:app --reload

# Using the package entry point
spot-fake-server
```

### Testing
```bash
# Run tests
python -m pytest tests/

# Run specific test
python tests/test_api.py

# Run with coverage
python -m pytest tests/ --cov=spot_fake_backend
```

### Code Quality
```bash
# Format code
black src/

# Lint code
flake8 src/

# Type checking
mypy src/
```

## 📚 Import Guidelines

### Internal Imports
```python
# Within package - use relative imports
from ..models.requests import URLAnalysisRequest
from ..core.analyzer import URLAnalyzer
from ..utils.config import GeminiConfig
```

### External Package Imports
```python
# External packages - absolute imports
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio
```

### Entry Point Usage
```python
# Package-level imports
from spot_fake_backend import app, URLAnalyzer
from spot_fake_backend.models import URLAnalysisRequest
```

## 🔒 Security Considerations

### Environment Variables
- Store in `config/.env` (gitignored)
- Sample template in `config/.env.sample`
- Load via `python-dotenv` in `utils/config.py`

### API Keys
- Never commit actual keys
- Use environment variable management
- Implement key rotation strategies

### Dependencies
- Specified in `config/requirements.txt`
- Version pinning for security
- Regular security updates

## 📈 Scalability Features

### Modular Architecture
- Easy to add new analysis engines
- Pluggable AI providers
- Scalable endpoint structure

### Package Distribution
- Installable via pip
- Docker containerization ready
- Cloud deployment compatible

### Configuration Management
- Environment-based configuration
- Multiple deployment environments
- Runtime configuration updates

## 🧪 Testing Strategy

### Unit Tests
- Core logic testing (`tests/test_analyzer.py`)
- Model validation testing
- Configuration testing

### Integration Tests
- API endpoint testing (`tests/test_api.py`)
- External service integration
- End-to-end workflows

### Performance Tests
- Load testing for batch operations
- Response time optimization
- Memory usage monitoring

## 📋 Maintenance Guidelines

### Code Organization
- Keep modules focused and cohesive
- Maintain clear separation of concerns
- Document public APIs thoroughly

### Version Management
- Semantic versioning in `pyproject.toml`
- Changelog maintenance
- Backward compatibility considerations

### Dependency Management
- Regular dependency updates
- Security vulnerability monitoring
- Compatibility testing

---

This structure provides a solid foundation for development, testing, deployment, and maintenance of the FastAPI URL Safety Analyzer backend service.