# FastAPI URL Safety Analyzer Backend

**Author: Sudarson Roy Pratihar**

## Overview

This is a FastAPI-based backend service for analyzing URL safety and legitimacy. The service provides comprehensive URL analysis including:

- URL structure analysis
- Suspicious pattern detection
- HTTP accessibility testing
- DNS analysis
- SSL certificate validation
- Security header analysis
- LLM-powered risk assessment

## Features

- **Multi-step Analysis**: Comprehensive analysis with structured results
- **Security Indicators**: Detailed security concerns and recommendations
- **Async Processing**: High-performance async operations
- **API Documentation**: Auto-generated OpenAPI docs
- **Health Monitoring**: Built-in health check endpoints
- **AI-Powered Analysis**: Google Gemini 2.5 Pro integration for advanced threat assessment
- **Environment-based Configuration**: Secure API key management via environment variables

## Installation

### Prerequisites

- Python 3.13.0 (recommended)
- pip3 package manager
- Google Gemini API key (for AI-powered analysis)

### Setup

1. **Environment Configuration**:
   ```bash
   cd backend
   
   # Copy sample environment file
   cp config/.env.sample config/.env
   
   # Edit .env file and add your Gemini API key
   # Get your API key from: https://aistudio.google.com/app/apikey
   nano config/.env  # or use your preferred editor
   ```

2. **Install Dependencies**:
   ```bash
   pip3 install -r config/requirements.txt
   # OR install the package in development mode
   pip3 install -e .
   ```

3. **Verify Installation**:
   ```bash
   python3 -c "import fastapi, uvicorn, httpx, dns.resolver; print('All dependencies installed successfully!')"
   ```

4. **Test Environment Setup**:
   ```bash
   python3 -c "
   from src.spot_fake_backend.utils.config import GeminiConfig
   config = GeminiConfig()
   print('✅ Gemini Configuration:', 'Working' if config.is_configured() else '❌ Failed')
   "
   ```

> 📖 **For detailed environment setup instructions, see [docs/ENVIRONMENT_SETUP.md](./docs/ENVIRONMENT_SETUP.md)**

## Running the Server

### Option 1: Using the startup script (Recommended)
```bash
python scripts/start_server.py
```

### Option 2: Direct uvicorn command with new package structure
```bash
uvicorn src.spot_fake_backend.api.main:app --host 0.0.0.0 --port 8000 --reload
```

### Option 3: Using the package entry point
```bash
spot-fake-server
```

## API Endpoints

The server will be available at `http://localhost:8000`

### Main Endpoints

- **GET /** - Root endpoint with API information
- **GET /health** - Health check endpoint
- **GET /api-status** - API status and configuration
- **POST /analyze** - Basic URL analysis
- **POST /comprehensive-analyze** - Comprehensive URL analysis with technical verification
- **POST /batch-analyze** - Batch analysis of multiple URLs
- **POST /scan** - Legacy scan endpoint for backward compatibility
- **WebSocket /ws/progress** - Real-time progress updates

### Interactive Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Usage Examples

### Basic Analysis
```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://www.example.com", "context": "Testing"}'
```

### Comprehensive Analysis
```bash
curl -X POST "http://localhost:8000/comprehensive-analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://www.example.com", "context": "Deep analysis"}'
```

### Batch Analysis
```bash
curl -X POST "http://localhost:8000/batch-analyze" \
     -H "Content-Type: application/json" \
     -d '{"urls": ["https://www.example.com", "https://www.google.com"], "context": "Multiple URLs"}'
```

### Health Check
```bash
curl http://localhost:8000/health
```

## Testing

Comprehensive testing tools are available to validate API accuracy and performance.

### Quick Accuracy Test
```bash
# Run quick benchmark (recommended for regular testing)
python tests/benchmark_api.py

# Run all tests
python tests/run_tests.py --test all
```

### Testing Options
```bash
# Basic API functionality test
python tests/test_api.py

# Unit tests for core logic
python tests/test_analyzer.py

# Comprehensive accuracy analysis
python tests/test_accuracy.py --output accuracy_report.md --json

# Performance benchmarking only
python tests/benchmark_api.py --output benchmark_results.json
```

### Testing Documentation
For detailed testing instructions, see:
- **[Testing Overview](./docs/TESTING.md)** - Complete testing guide and workflow
- **[Accuracy Testing](./docs/ACCURACY_TESTING.md)** - Detailed accuracy evaluation methods
- **[Testing Scripts](./docs/TESTING_SCRIPTS.md)** - Documentation for all testing tools

**Expected Accuracy Targets:**
- Overall Accuracy: ≥85%
- Safe URL Detection: ≥90%
- Response Time: ≤3 seconds
- Consistency: ≥95%

## Project Structure

This backend follows a structured Python package organization:

```
backend/
├── src/spot_fake_backend/          # Main package
│   ├── api/                        # FastAPI endpoints
│   ├── core/                       # Business logic
│   ├── models/                     # Data models
│   └── utils/                      # Configuration and utilities
├── docs/                           # Documentation
├── tests/                          # Unit tests
├── scripts/                        # Development scripts
├── config/                         # Configuration files
├── setup.py                        # Package setup
└── pyproject.toml                  # Modern package configuration
```

For detailed structure information, see [docs/PROJECT_STRUCTURE.md](./docs/PROJECT_STRUCTURE.md).

## Configuration

The application uses the following default settings:
- **Host**: 0.0.0.0 (all interfaces)
- **Port**: 8000
- **Timeout**: 45 seconds for AI requests
- **SSL Verification**: Enabled

### Environment Variables

The application supports extensive configuration via environment variables in `config/.env`:

- **GEMINI_API_KEY**: Google Gemini API authentication key (required)
- **GEMINI_MODEL**: AI model version (default: gemini-2.5-pro)
- **GEMINI_BASE_URL**: API base URL (default: https://generativelanguage.googleapis.com/v1beta)
- **MAX_TOKENS**: Maximum tokens for AI responses (default: 2000)
- **REQUEST_TIMEOUT**: API request timeout in seconds (default: 45)
- **DEBUG_MODE**: Enable debug logging (default: False)
- **CORS_ORIGINS**: Allowed CORS origins (default: *)

See [docs/ENVIRONMENT_SETUP.md](./docs/ENVIRONMENT_SETUP.md) for complete configuration reference.

## Dependencies

### Core Dependencies
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `pydantic` - Data validation
- `httpx` - Async HTTP client
- `dnspython` - DNS operations

### AI Integration
- `google-generativeai` - Google Gemini API client
- `python-dotenv` - Environment variable management

### Security & SSL
- `cryptography` - Cryptographic operations
- `pyOpenSSL` - SSL/TLS operations
- `certifi` - Certificate validation

### Development
- `pytest` - Testing framework
- `pytest-asyncio` - Async testing support

## Architecture

### Modular Design
- **API Layer** (`api/`): FastAPI routes and request handling
- **Core Layer** (`core/`): Business logic and analysis engines
- **Models Layer** (`models/`): Data validation and schemas
- **Utils Layer** (`utils/`): Configuration and helpers

### URL Analyzer Class
The `URLAnalyzer` class in `core/analyzer.py` provides the core analysis functionality:
- Pattern detection
- DNS resolution
- SSL certificate validation
- HTTP security headers analysis
- Threat intelligence integration
- Google Gemini 2.5 Pro AI integration

### Response Models
- `URLAnalysisResponse` - Main analysis result
- `StepResult` - Individual analysis step results
- `SecurityIndicator` - Security concerns and warnings

## Security Features

1. **Pattern Detection**: Identifies suspicious URL patterns
2. **DNS Analysis**: Comprehensive DNS record analysis
3. **SSL Validation**: Certificate chain and security validation
4. **Security Headers**: HTTP security header analysis
5. **AI-Powered Analysis**: Google Gemini 2.5 Pro threat assessment
6. **Environment Security**: Secure API key management

## Development

### Installation for Development
```bash
# Install in development mode
pip3 install -e .

# Install with development dependencies
pip3 install -e ".[dev]"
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

### Adding Features

1. Extend the `URLAnalyzer` class for new analysis methods
2. Add new Pydantic models in the `models/` package
3. Create new API endpoints in the `api/` package
4. Update tests in the `tests/` directory

## Documentation

Comprehensive documentation is available in the `docs/` directory:

- **[API_DOCUMENTATION.md](./docs/API_DOCUMENTATION.md)** - Complete API reference
- **[ENVIRONMENT_SETUP.md](./docs/ENVIRONMENT_SETUP.md)** - Setup and installation guide
- **[GEMINI_SETUP.md](./docs/GEMINI_SETUP.md)** - AI service configuration
- **[PROJECT_STRUCTURE.md](./docs/PROJECT_STRUCTURE.md)** - Backend architecture details
- **[BUG_FIX_LOG.md](./docs/BUG_FIX_LOG.md)** - Bug tracking and fixes

## Troubleshooting

### Common Issues

1. **Module Import Errors**:
   - Ensure all dependencies are installed: `pip install -r config/requirements.txt`
   - Check Python version: `python3 --version` (requires 3.13.0)

2. **Port Already in Use**:
   - Check for running processes: `lsof -i :8000`
   - Kill existing process or use different port

3. **SSL/DNS Errors**:
   - Check network connectivity
   - Verify DNS resolution: `nslookup example.com`

4. **Gemini API Issues**:
   - Verify API key is correctly set in `config/.env`
   - Check API key permissions and quotas
   - See [docs/GEMINI_SETUP.md](./docs/GEMINI_SETUP.md)

### Logging

The application uses uvicorn's built-in logging. Increase verbosity with:
```bash
uvicorn src.spot_fake_backend.api.main:app --log-level debug
```

## Future Enhancements

- Enhanced AI model integration options
- Advanced threat intelligence feeds
- Database integration for analysis history
- Rate limiting and authentication
- Docker containerization
- Monitoring and metrics collection
- Caching layer for improved performance

## License

This project is part of the spot-fake application suite.

---

**Last Updated**: 2025-08-31  
**Package Version**: 1.0.0