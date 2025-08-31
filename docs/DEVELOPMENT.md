# Development Guide

## Getting Started

This guide will help you set up the development environment and understand the codebase structure for contributing to Spot-Fake.

## Prerequisites

### Required Software
- **Node.js**: 18.0.0 or higher
- **Python**: 3.13.0 (required for python-whois compatibility)
- **npm**: 8.0.0 or higher
- **Git**: Latest version

### Optional but Recommended
- **VS Code** with extensions:
  - Python
  - ES7+ React/Redux/React-Native snippets
  - Tailwind CSS IntelliSense
  - FastAPI
- **Postman** or **Insomnia** for API testing

## Development Environment Setup

### 1. Clone and Install
```bash
# Clone the repository
git clone <repository-url>
cd spot-fake

# Install all dependencies
./install.sh
```

### 2. Environment Configuration
```bash
# Copy environment template
cp config/.env.sample config/.env

# Edit with your API keys
nano config/.env
```

### 3. Verify Installation
```bash
# Run health check
./health-check.sh

# Start development servers
./quick-start.sh
```

## Project Structure Deep Dive

### Backend Architecture (`backend/src/spot_fake_backend/`)

```
src/spot_fake_backend/
├── api/                    # FastAPI application
│   ├── main.py            # Application entry point
│   ├── dependencies.py    # Dependency injection
│   └── middleware.py      # CORS and other middleware
├── core/                  # Business logic
│   ├── analyzer.py        # Main analysis engine
│   ├── safe_browsing.py   # Google Safe Browsing client
│   ├── dns_analyzer.py    # DNS analysis logic
│   ├── whois_analyzer.py  # WHOIS analysis logic
│   └── ml_classifier.py   # Pattern detection (rule-based)
├── models/                # Data models
│   ├── requests.py        # Request models
│   ├── responses.py       # Response models
│   └── schemas.py         # Database schemas
└── utils/                 # Utility functions
    ├── cache.py           # Caching implementation
    ├── config.py          # Configuration management
    └── logger.py          # Logging setup
```

### Frontend Architecture (`frontend/src/`)

```
src/
├── api/                   # API communication
│   └── scanApi.js         # Centralized API client
├── components/            # Reusable UI components
│   ├── ui/               # Base UI components
│   ├── ScannerForm.jsx    # URL input form
│   └── ResultsCard.jsx    # Results display
├── pages/                 # Main application pages
│   ├── SpotTheFakeApp.jsx # Wizard interface
│   └── SimpleIntegration.jsx # Simple testing interface
├── hooks/                 # Custom React hooks
├── utils/                 # Utility functions
└── App.jsx               # Application root
```

## Development Workflow

### 1. Starting Development
```bash
# Start both frontend and backend
./quick-start.sh

# Or start individually
cd backend && source venv/bin/activate && uvicorn src.spot_fake_backend.api.main:app --reload
cd frontend && npm run dev
```

### 2. Making Changes

#### Backend Changes
1. Modify files in `backend/src/spot_fake_backend/`
2. FastAPI auto-reloads on file changes
3. Test changes at http://localhost:8000/docs

#### Frontend Changes
1. Modify files in `frontend/src/`
2. Vite hot-reloads automatically
3. View changes at http://localhost:5173

### 3. Testing Changes
```bash
# Run health check
./health-check.sh

# Test specific endpoints
curl -X POST http://localhost:8000/smart-shield \
  -H "Content-Type: application/json" \
  -d '{"url": "https://google.com"}'
```

## Code Standards

### Python (Backend)

#### Style Guide
- Follow **PEP 8** standards
- Use **type hints** for all functions
- Maximum line length: **88 characters** (Black formatter)
- Use **docstrings** for all public functions and classes

#### Example:
```python
from typing import Optional
from pydantic import BaseModel

class AnalysisRequest(BaseModel):
    """Request model for URL analysis."""
    
    url: str
    context: Optional[str] = None
    pro_addon: bool = False

async def analyze_url(request: AnalysisRequest) -> AnalysisResponse:
    """
    Analyze a URL for safety and authenticity.
    
    Args:
        request: Analysis request containing URL and options
        
    Returns:
        AnalysisResponse: Detailed analysis results
        
    Raises:
        ValueError: If URL format is invalid
    """
    # Implementation here
    pass
```

#### Error Handling
```python
from fastapi import HTTPException
from spot_fake_backend.utils.logger import get_logger

logger = get_logger(__name__)

async def safe_operation():
    try:
        # Risky operation
        result = await external_api_call()
        return result
    except ExternalAPIError as e:
        logger.error(f"External API failed: {str(e)}")
        raise HTTPException(
            status_code=503,
            detail="External service unavailable"
        )
    except Exception as e:
        logger.exception("Unexpected error in safe_operation")
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )
```

### JavaScript/React (Frontend)

#### Style Guide
- Use **ES6+** features
- **Functional components** with hooks
- **Camel case** for variables and functions
- **Pascal case** for components

#### Example:
```javascript
import { useState, useEffect } from 'react';
import { smartShieldScan } from '../api/scanApi';

export default function ScannerForm({ onResults }) {
  const [url, setUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      const results = await smartShieldScan(url);
      onResults(results);
    } catch (err) {
      setError(err.message || 'Analysis failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      {/* Form content */}
    </form>
  );
}
```

#### Error Handling
```javascript
// In API client (scanApi.js)
export async function smartShieldScan(url, context = '') {
  try {
    const response = await fetch(`${API_BASE_URL}/smart-shield`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ url, context }),
      signal: AbortSignal.timeout(30000), // 30 second timeout
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.error?.message || `HTTP ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    if (error.name === 'AbortError') {
      throw new Error('Request timed out. Please try again.');
    }
    throw error;
  }
}
```

## Adding New Features

### 1. Backend API Endpoint

#### Step 1: Define Models
```python
# In models/requests.py
class NewFeatureRequest(BaseModel):
    url: str
    feature_option: bool = False

# In models/responses.py
class NewFeatureResponse(BaseModel):
    result: str
    metadata: dict
```

#### Step 2: Implement Logic
```python
# In core/new_feature.py
async def process_new_feature(url: str, option: bool) -> dict:
    """Implement your feature logic here."""
    # Your implementation
    return {"result": "success"}
```

#### Step 3: Create Endpoint
```python
# In api/main.py
@app.post("/new-feature", response_model=NewFeatureResponse)
async def new_feature_endpoint(request: NewFeatureRequest):
    """New feature endpoint."""
    try:
        result = await process_new_feature(request.url, request.feature_option)
        return NewFeatureResponse(**result)
    except Exception as e:
        logger.exception("New feature failed")
        raise HTTPException(status_code=500, detail=str(e))
```

### 2. Frontend Integration

#### Step 1: Add API Function
```javascript
// In api/scanApi.js
export async function newFeatureAnalysis(url, option = false) {
  const response = await fetch(`${API_BASE_URL}/new-feature`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url, feature_option: option }),
  });

  if (!response.ok) {
    throw new Error(`Analysis failed: ${response.status}`);
  }

  return await response.json();
}
```

#### Step 2: Create Component
```javascript
// In components/NewFeatureComponent.jsx
import { useState } from 'react';
import { newFeatureAnalysis } from '../api/scanApi';

export default function NewFeatureComponent() {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleAnalyze = async (url) => {
    setLoading(true);
    try {
      const result = await newFeatureAnalysis(url);
      setResult(result);
    } catch (error) {
      console.error('Feature failed:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      {/* Component JSX */}
    </div>
  );
}
```

## Testing

### Backend Testing
```python
# tests/test_analyzer.py
import pytest
from spot_fake_backend.core.analyzer import analyze_url

@pytest.mark.asyncio
async def test_analyze_safe_url():
    """Test analysis of a known safe URL."""
    request = AnalysisRequest(url="https://www.google.com")
    result = await analyze_url(request)
    
    assert result.overall_safety_rating == "SAFE"
    assert result.risk_level == "LOW"
    assert result.confidence_level > 0.8

@pytest.mark.asyncio
async def test_analyze_invalid_url():
    """Test analysis with invalid URL."""
    request = AnalysisRequest(url="not-a-url")
    
    with pytest.raises(ValueError):
        await analyze_url(request)
```

### Frontend Testing
```javascript
// tests/ScannerForm.test.jsx
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import ScannerForm from '../src/components/ScannerForm';

test('submits form with valid URL', async () => {
  const mockOnResults = jest.fn();
  render(<ScannerForm onResults={mockOnResults} />);
  
  const input = screen.getByPlaceholderText(/enter url/i);
  const button = screen.getByRole('button', { name: /analyze/i });
  
  fireEvent.change(input, { target: { value: 'https://google.com' } });
  fireEvent.click(button);
  
  await waitFor(() => {
    expect(mockOnResults).toHaveBeenCalled();
  });
});
```

### Running Tests
```bash
# Backend tests
cd backend
source venv/bin/activate
pytest tests/ -v

# Frontend tests
cd frontend
npm test
```

## Debugging

### Backend Debugging
1. **Enable Debug Mode**: Set `DEBUG=True` in `.env`
2. **Check Logs**: Monitor console output or log files
3. **Use FastAPI Docs**: Visit http://localhost:8000/docs for interactive testing
4. **Health Check**: Use `./health-check.sh` to validate configuration

### Frontend Debugging
1. **Browser DevTools**: Check console for errors and network requests
2. **React DevTools**: Install browser extension for component inspection
3. **Network Tab**: Monitor API calls and responses
4. **Simple Integration**: Use the testing interface at http://localhost:5173

### Common Issues

#### 1. ModuleNotFoundError
```bash
# Fix Python path
export PYTHONPATH="${PWD}/src:${PYTHONPATH}"
source backend/venv/bin/activate
```

#### 2. CORS Issues
```python
# Ensure CORS is configured in main.py
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

#### 3. API Key Issues
- Verify keys are in `config/.env`
- Check API quotas and billing
- Test with health check endpoint

## Performance Optimization

### Backend
- **Caching**: Use built-in cache for repeated requests
- **Async Operations**: Leverage async/await for I/O operations
- **Connection Pooling**: Reuse HTTP connections
- **Parallel Processing**: Use asyncio.gather() for concurrent operations

### Frontend
- **Lazy Loading**: Load components on demand
- **Memoization**: Use React.memo for expensive components
- **Debouncing**: Debounce user inputs to reduce API calls
- **Error Boundaries**: Implement error boundaries for better UX

## Deployment Considerations

### Environment Variables
```bash
# Production settings
DEBUG=False
LOG_LEVEL=WARNING
CORS_ORIGINS=https://your-domain.com
```

### Security
- Use HTTPS in production
- Implement rate limiting
- Validate all inputs
- Use environment-specific CORS settings

### Monitoring
- Implement health checks
- Monitor API response times
- Track error rates
- Set up alerting

## Contributing Guidelines

### 1. Code Review Process
1. Create feature branch from `main`
2. Implement changes with tests
3. Run `./health-check.sh` to validate
4. Create pull request with description
5. Address review feedback
6. Merge after approval

### 2. Commit Messages
```
feat: add new analysis endpoint for domain reputation
fix: resolve caching issue in Safe Browsing integration
docs: update API documentation with new examples
test: add unit tests for URL validation
```

### 3. Pull Request Template
- **Description**: What does this PR do?
- **Testing**: How was this tested?
- **Breaking Changes**: Any breaking changes?
- **Screenshots**: For UI changes

## Resources

### Documentation
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Tailwind CSS](https://tailwindcss.com/)

### APIs
- [Google Safe Browsing API](https://developers.google.com/safe-browsing)
- [Google AI/Gemini API](https://ai.google.dev/)

### Development Tools
- [Postman Collections](./postman/) - API testing
- [VS Code Settings](./.vscode/) - Recommended IDE configuration