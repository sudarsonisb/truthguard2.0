# FastAPI URL Safety Analyzer - API Documentation
**Author: Sudarson Roy Pratihar**

## Overview

This document provides comprehensive documentation for all REST API endpoints in the Spot-Fake URL Safety Analyzer service. The service uses FastAPI with Gemini 2.5 Pro AI integration to provide advanced URL safety analysis and threat detection.

## Table of Contents

- [Base Configuration](#base-configuration)
- [Authentication](#authentication)
- [Main Analysis Endpoints](#main-analysis-endpoints)
- [Monitoring Endpoints](#monitoring-endpoints)
- [Legacy Endpoints](#legacy-endpoints)
- [WebSocket Endpoints](#websocket-endpoints)
- [Response Models](#response-models)
- [Error Handling](#error-handling)
- [Usage Examples](#usage-examples)
- [Rate Limiting](#rate-limiting)
- [Testing](#testing)

## Base Configuration

### Service Information
- **Service Name**: FastAPI URL Safety Analyzer
- **Version**: 1.0.0
- **Base URL**: `http://localhost:8000`
- **Framework**: FastAPI with Python 3.13.0
- **AI Integration**: Google Gemini 2.5 Pro
- **Documentation**: Auto-generated Swagger UI and ReDoc

### Interactive Documentation
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

## Authentication

Currently, the service does not require authentication. All endpoints are publicly accessible. For production deployment, consider implementing:
- API key authentication
- Rate limiting per IP/user
- CORS policy restrictions

## Main Analysis Endpoints

### 1. Root Endpoint

#### `GET /`
**Description**: Service information and API discovery endpoint.

**Request**: No parameters required.

**Response**:
```json
{
  "message": "URL Safety Analyzer API",
  "docs": "/docs"
}
```

**Example**:
```bash
curl http://localhost:8000/
```

---

### 2. Basic URL Analysis

#### `POST /analyze`
**Description**: Performs basic URL safety analysis including structure analysis, pattern detection, and accessibility testing with AI-powered assessment.

**Request Body**:
```json
{
  "url": "string (required)",
  "context": "string (optional)"
}
```

**Response Model**: `URLAnalysisResponse`

**Features**:
- URL structure parsing
- Suspicious pattern detection
- HTTP accessibility testing
- Basic Gemini 2.5 Pro AI analysis
- Security indicators generation

**Example**:
```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{
       "url": "https://example.com",
       "context": "Testing suspicious domain"
     }'
```

**Response Example**:
```json
{
  "url": "https://example.com",
  "overall_safety_rating": "SAFE",
  "risk_level": "LOW",
  "confidence_level": "HIGH",
  "step_results": [
    {
      "step": "url_structure_analysis",
      "analysis": {
        "protocol": "https",
        "main_domain": "example.com",
        "subdomain_count": 0
      },
      "risk_level": "LOW",
      "findings": ["Domain: example.com", "Protocol: https"]
    }
  ],
  "security_indicators": [],
  "recommendations": ["Domain appears legitimate"],
  "timestamp": "2025-08-31T12:00:00.000Z"
}
```

---

### 3. Comprehensive URL Analysis

#### `POST /comprehensive-analyze`
**Description**: Advanced URL analysis combining technical verification with comprehensive AI intelligence.

**Request Body**:
```json
{
  "url": "string (required)",
  "context": "string (optional)"
}
```

**Response Model**: `URLAnalysisResponse`

**Features**:
- All basic analysis features
- DNS analysis and resolution
- SSL certificate validation
- Security headers analysis
- Enhanced Gemini 2.5 Pro assessment
- Parallel technical verification

**Example**:
```bash
curl -X POST "http://localhost:8000/comprehensive-analyze" \
     -H "Content-Type: application/json" \
     -d '{
       "url": "https://suspicious-site.com",
       "context": "Deep technical analysis required"
     }'
```

---

### 4. Batch URL Analysis

#### `POST /batch-analyze`
**Description**: Analyze multiple URLs simultaneously with parallel processing.

**Request Body**:
```json
["url1", "url2", "url3", ...]
```

**Limitations**:
- Maximum 10 URLs per batch
- Each URL processed independently
- Individual success/failure tracking

**Response**:
```json
{
  "batch_results": [
    {
      "url": "https://example1.com",
      "result": { /* URLAnalysisResponse */ },
      "status": "success"
    },
    {
      "url": "https://invalid-url",
      "error": "Connection failed",
      "status": "failed"
    }
  ],
  "processed_count": 2
}
```

**Example**:
```bash
curl -X POST "http://localhost:8000/batch-analyze" \
     -H "Content-Type: application/json" \
     -d '["https://google.com", "https://github.com", "https://stackoverflow.com"]'
```

---

## Monitoring Endpoints

### 1. Health Check

#### `GET /health`
**Description**: Service health status with Gemini AI configuration check.

**Response**:
```json
{
  "status": "healthy",
  "timestamp": "2025-08-31T12:00:00.000Z",
  "gemini_configured": true,
  "gemini_model": "gemini-2.5-pro"
}
```

**Example**:
```bash
curl http://localhost:8000/health
```

---

### 2. API Configuration Status

#### `GET /api-status`
**Description**: Detailed API configuration and environment status.

**Response**:
```json
{
  "gemini_ai": {
    "configured": true,
    "model": "gemini-2.5-pro",
    "base_url": "https://generativelanguage.googleapis.com/v1beta",
    "max_tokens": 2000,
    "temperature": 0.3,
    "api_key_present": true
  },
  "environment": {
    "debug_mode": false,
    "log_level": "INFO",
    "max_batch_size": 10
  }
}
```

**Example**:
```bash
curl http://localhost:8000/api-status | python3 -m json.tool
```

---

## Legacy Endpoints

### Legacy Scan Endpoint

#### `POST /scan` (app.py)
**Description**: Legacy scanning endpoint for backward compatibility.

**Request Body**:
```json
{
  "url": "string",
  "appName": "string",
  "scanMode": "string",
  "proAddon": boolean,
  "truthGuard": boolean
}
```

**Note**: This endpoint is deprecated. Use `/analyze` or `/comprehensive-analyze` for new implementations.

---

## WebSocket Endpoints

### Progress Tracking

#### `WebSocket /ws/progress`
**Description**: Real-time progress updates for scanning operations.

**Protocol**: WebSocket
**Connection**: `ws://localhost:8000/ws/progress`

**Progress Steps**:
1. "Analyzing..."
2. "Checking WHOIS..."
3. "Checking App Metadata..."
4. "Checking DNS Patterns..."
5. "Checking UI Similarity..."
6. "Checking Language..."
7. "Classifying apps or websites based on risk..."
8. "Completed!"

**Example** (JavaScript):
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/progress');
ws.onmessage = function(event) {
    console.log('Progress:', event.data);
};
```

---

## Response Models

### URLAnalysisResponse
```json
{
  "url": "string",
  "overall_safety_rating": "SAFE|SUSPICIOUS|DANGEROUS",
  "risk_level": "LOW|MEDIUM|HIGH",
  "confidence_level": "LOW|MEDIUM|HIGH",
  "step_results": [
    {
      "step": "string",
      "analysis": "object",
      "risk_level": "string",
      "findings": ["string"]
    }
  ],
  "security_indicators": [
    {
      "indicator": "string",
      "severity": "LOW|MEDIUM|HIGH",
      "details": "string"
    }
  ],
  "recommendations": ["string"],
  "timestamp": "ISO 8601 string"
}
```

### StepResult
```json
{
  "step": "string (step name)",
  "analysis": "object (step-specific data)",
  "risk_level": "LOW|MEDIUM|HIGH",
  "findings": ["array of findings"]
}
```

### SecurityIndicator
```json
{
  "indicator": "string (indicator name)",
  "severity": "LOW|MEDIUM|HIGH",
  "details": "string (detailed explanation)"
}
```

---

## Error Handling

### HTTP Status Codes
- **200**: Success
- **400**: Bad Request (invalid URL format)
- **422**: Validation Error (missing required fields)
- **500**: Internal Server Error (analysis failure)

### Error Response Format
```json
{
  "detail": "Error description"
}
```

### Common Errors
1. **Invalid URL Format**: Ensure URLs include protocol (http/https)
2. **Gemini API Unavailable**: Check API key configuration
3. **Network Timeout**: Target URL unreachable
4. **Rate Limit Exceeded**: Wait before making more requests

---

## Usage Examples

### Frontend Integration (React)
```javascript
// Example scanApi.js integration
export async function analyzeSite(url, context) {
  const response = await fetch("http://localhost:8000/analyze", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ url, context }),
  });
  return response.json();
}
```

### Python Client
```python
import requests

def analyze_url(url, context=None):
    payload = {"url": url}
    if context:
        payload["context"] = context
    
    response = requests.post(
        "http://localhost:8000/analyze",
        json=payload
    )
    return response.json()

# Usage
result = analyze_url("https://example.com", "Security check")
print(f"Risk Level: {result['risk_level']}")
```

### cURL Examples
```bash
# Basic health check
curl http://localhost:8000/health

# Simple analysis
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com"}'

# Comprehensive analysis with context
curl -X POST "http://localhost:8000/comprehensive-analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://suspicious-domain.com", "context": "Phishing investigation"}'

# Batch analysis
curl -X POST "http://localhost:8000/batch-analyze" \
     -H "Content-Type: application/json" \
     -d '["https://site1.com", "https://site2.com"]'

# Configuration check
curl http://localhost:8000/api-status | jq .
```

---

## Rate Limiting

### Current Limits
- **Batch Analysis**: Maximum 10 URLs per request
- **Request Timeout**: 45 seconds per analysis
- **Gemini API**: Subject to Google's rate limits

### Environment Configuration
```env
RATE_LIMIT_REQUESTS=100
RATE_LIMIT_PERIOD=60
MAX_BATCH_SIZE=10
REQUEST_TIMEOUT=45
```

### Recommended Limits for Production
- **Per IP**: 100 requests per minute
- **Per User**: 1000 requests per hour
- **Batch Size**: 5 URLs maximum
- **Concurrent Requests**: 10 per client

---

## Testing

### Automated Testing
Run the comprehensive test suite:
```bash
cd backend
python3 test_api.py
```

### Manual Testing Checklist
- [ ] Root endpoint responds correctly
- [ ] Health check shows "healthy" status
- [ ] API status shows Gemini configuration
- [ ] Basic analysis works with valid URL
- [ ] Comprehensive analysis includes technical data
- [ ] Batch analysis processes multiple URLs
- [ ] Invalid URLs return appropriate errors
- [ ] WebSocket connection works for progress tracking

### Test URLs for Verification
```bash
# Safe URLs
https://www.google.com
https://www.github.com
https://www.stackoverflow.com

# Test URLs (may trigger warnings)
http://example.com  # HTTP instead of HTTPS
https://127.0.0.1   # IP address instead of domain

# Invalid URLs for error testing
invalid-url
ftp://file-server.com
```

---

## Performance Considerations

### Response Times
- **Basic Analysis**: 2-5 seconds
- **Comprehensive Analysis**: 5-15 seconds
- **Batch Analysis**: 10-30 seconds (depends on batch size)

### Optimization Tips
1. Use basic analysis for quick checks
2. Use comprehensive analysis for detailed investigation
3. Implement client-side caching for repeated URLs
4. Use batch analysis for bulk processing
5. Monitor Gemini API usage and costs

---

## Security Considerations

### API Security
- No authentication currently implemented
- All endpoints publicly accessible
- CORS enabled for all origins (`*`)

### Data Privacy
- URLs are processed but not stored permanently
- Analysis results are not logged
- Gemini API calls follow Google's privacy policies

### Production Recommendations
1. Implement API key authentication
2. Add rate limiting per client
3. Restrict CORS to specific domains
4. Enable HTTPS only
5. Add request logging and monitoring
6. Implement input sanitization
7. Add API versioning

---

## Troubleshooting

### Common Issues

#### 1. Service Won't Start
```bash
# Check Python version
python3 --version  # Should be 3.13.0

# Check dependencies
pip install -r requirements.txt

# Check environment configuration
python3 -c "from dotenv import load_dotenv; load_dotenv(); import os; print('Gemini API Key:', bool(os.getenv('GEMINI_API_KEY')))"
```

#### 2. Gemini API Errors
```bash
# Verify API key
curl http://localhost:8000/api-status

# Check Gemini configuration
python3 -c "
from fastapi_url_safety_analyzer import GeminiConfig
config = GeminiConfig()
print(f'Configured: {config.is_configured()}')
print(f'Model: {config.model_name}')
"
```

#### 3. Analysis Failures
- Check network connectivity to target URLs
- Verify URL format includes protocol
- Check server logs for detailed error messages
- Test with known good URLs first

### Debug Commands
```bash
# Start server with debug logging
DEBUG_MODE=True python3 start_server.py

# Test specific endpoint
curl -v http://localhost:8000/health

# Check server logs
tail -f /var/log/uvicorn.log  # or check console output

# Validate environment
python3 -c "
import os
from dotenv import load_dotenv
load_dotenv()
print('Environment variables:')
for key in ['GEMINI_API_KEY', 'GEMINI_MODEL', 'GEMINI_BASE_URL']:
    print(f'{key}: {bool(os.getenv(key))}')
"
```

---

## API Changelog

### Version 1.0.0 (Current)
- Initial FastAPI implementation
- Gemini 2.5 Pro integration
- Basic and comprehensive analysis endpoints
- Batch processing support
- WebSocket progress tracking
- Health monitoring endpoints

### Planned Features
- Authentication system
- API versioning
- Enhanced rate limiting
- Database integration for result caching
- Advanced threat intelligence
- Custom analysis templates

---

## Support and Resources

### Documentation Links
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Google Gemini API](https://ai.google.dev/docs)
- [Environment Setup Guide](./ENVIRONMENT_SETUP.md)
- [Gemini Configuration](./GEMINI_SETUP.md)

### Development Resources
- **Start Server**: `python3 start_server.py`
- **Test Suite**: `python3 test_api.py`
- **Interactive Docs**: `http://localhost:8000/docs`
- **Health Check**: `http://localhost:8000/health`

### Getting Help
1. Check the troubleshooting section above
2. Review environment configuration
3. Test with known working URLs
4. Check server logs for detailed errors
5. Verify Gemini API configuration

---

**Last Updated**: 2025-08-31  
**API Version**: 1.0.0  
**Author**: Sudarson Roy Pratihar