# API Documentation

## Overview

The Spot-Fake API provides comprehensive URL safety analysis through multiple endpoints. The API is built with FastAPI and includes automatic documentation via OpenAPI/Swagger.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, the API does not require authentication for basic endpoints. However, some features require API keys configured in the environment:

- `SAFE_BROWSING_API_KEY` - For Google Safe Browsing integration
- `GEMINI_API_KEY` - For Pro Add-on AI analysis

## Content Type

All API requests should use `application/json` content type.

## Rate Limiting

- **Smart Shield**: 100 requests/minute
- **Comprehensive Analysis**: 20 requests/minute
- **Safe Browsing**: 50 requests/minute

## Endpoints

### 1. Smart Shield Analysis

Ultra-fast URL analysis with caching and rule-based detection.

**Endpoint:** `POST /smart-shield`

**Request:**
```json
{
  "url": "string (required)",
  "context": "string (optional)"
}
```

**Response:**
```json
{
  "url": "https://example.com",
  "overall_safety_rating": "SAFE|SUSPICIOUS|DANGEROUS",
  "risk_level": "LOW|MEDIUM|HIGH|CRITICAL",
  "confidence_level": 0.95,
  "analysis_steps": [
    {
      "step": "Safe Browsing Check",
      "status": "completed|failed|skipped",
      "result": "No threats detected",
      "duration": 0.15
    }
  ],
  "security_indicators": {
    "ssl_valid": true,
    "domain_age_days": 365,
    "reputation_score": 8.5,
    "threat_types": []
  },
  "recommendations": [
    "The website appears to be safe for browsing"
  ],
  "metadata": {
    "analysis_time": 0.15,
    "cache_hit": false,
    "api_version": "1.0",
    "timestamp": "2025-01-01T12:00:00Z"
  }
}
```

**Status Codes:**
- `200` - Analysis completed successfully
- `400` - Invalid URL format
- `422` - Validation error
- `500` - Internal server error

### 2. Comprehensive Analysis

Deep analysis with multiple security checks and optional AI insights.

**Endpoint:** `POST /comprehensive-analyze`

**Request:**
```json
{
  "url": "string (required)",
  "context": "string (optional)",
  "pro_addon": "boolean (optional, default: false)"
}
```

**Response:**
```json
{
  "url": "https://example.com",
  "overall_safety_rating": "SAFE",
  "risk_level": "LOW",
  "confidence_level": 0.98,
  "analysis_steps": [
    {
      "step": "Safe Browsing Check",
      "status": "completed",
      "result": "No threats detected",
      "duration": 0.21
    },
    {
      "step": "DNS Analysis",
      "status": "completed",
      "result": "Legitimate DNS records",
      "duration": 0.45
    },
    {
      "step": "WHOIS Analysis",
      "status": "completed",
      "result": "Domain registered 2+ years ago",
      "duration": 1.2
    },
    {
      "step": "SSL Certificate Check",
      "status": "completed",
      "result": "Valid SSL certificate",
      "duration": 0.8
    }
  ],
  "security_indicators": {
    "ssl_valid": true,
    "ssl_issuer": "Let's Encrypt",
    "ssl_expiry": "2025-06-01",
    "domain_age_days": 730,
    "registrar": "Example Registrar",
    "dns_records": {
      "a_records": ["192.168.1.1"],
      "mx_records": ["mail.example.com"],
      "ns_records": ["ns1.example.com"]
    },
    "reputation_score": 9.2,
    "threat_types": [],
    "suspicious_patterns": []
  },
  "recommendations": [
    "The website has a valid SSL certificate",
    "Domain has been registered for over 2 years",
    "No suspicious patterns detected"
  ],
  "pro_analysis": {
    "enabled": false,
    "reasoning": "Pro Add-on not enabled",
    "threat_explanation": null,
    "confidence_reasoning": null
  },
  "metadata": {
    "analysis_time": 15.2,
    "cache_hit": false,
    "api_version": "1.0",
    "timestamp": "2025-01-01T12:00:00Z"
  }
}
```

### 3. Safe Browsing Check

Direct Google Safe Browsing API check.

**Endpoint:** `POST /safe-browsing-check`

**Request:**
```json
{
  "url": "string (required)"
}
```

**Response:**
```json
{
  "url": "https://example.com",
  "safe": true,
  "threat_types": [],
  "cache_hit": false,
  "response_time": 0.18,
  "api_version": "v4"
}
```

**Threat Types:**
- `MALWARE` - Malicious software
- `SOCIAL_ENGINEERING` - Phishing/deceptive sites
- `UNWANTED_SOFTWARE` - Unwanted downloads
- `POTENTIALLY_HARMFUL_APPLICATION` - Harmful mobile apps

### 4. Batch Analysis

Analyze multiple URLs in a single request.

**Endpoint:** `POST /batch-analyze`

**Request:**
```json
{
  "urls": [
    "https://example1.com",
    "https://example2.com"
  ],
  "analysis_mode": "smart-shield|comprehensive",
  "pro_addon": false
}
```

**Response:**
```json
{
  "results": [
    {
      "url": "https://example1.com",
      "status": "completed",
      "result": {
        // ... standard analysis result
      }
    },
    {
      "url": "https://example2.com",
      "status": "failed",
      "error": "Invalid URL format"
    }
  ],
  "summary": {
    "total_urls": 2,
    "completed": 1,
    "failed": 1,
    "total_time": 2.5
  }
}
```

### 5. Health Check

Check API service health and dependencies.

**Endpoint:** `GET /health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-01-01T12:00:00Z",
  "version": "1.0.0",
  "dependencies": {
    "safe_browsing_api": "available",
    "gemini_api": "available",
    "database": "connected"
  }
}
```

### 6. API Status

Detailed status of all API components and configurations.

**Endpoint:** `GET /api-status`

**Response:**
```json
{
  "api_version": "1.0.0",
  "status": "operational",
  "services": {
    "safe_browsing": {
      "status": "operational",
      "api_key_configured": true,
      "last_check": "2025-01-01T11:59:00Z",
      "cache_size": 150
    },
    "gemini": {
      "status": "operational",
      "api_key_configured": true,
      "model": "gemini-2.5-pro"
    },
    "dns_resolver": {
      "status": "operational"
    }
  },
  "cache": {
    "hit_rate": 0.75,
    "total_entries": 150,
    "memory_usage": "12MB"
  },
  "performance": {
    "avg_smart_shield_time": 0.15,
    "avg_comprehensive_time": 15.2,
    "requests_per_minute": 45
  }
}
```

## WebSocket Support

Real-time updates for long-running analysis.

**Endpoint:** `WS /ws/analysis/{analysis_id}`

**Messages:**
```json
{
  "type": "progress",
  "step": "DNS Analysis",
  "progress": 60,
  "message": "Analyzing DNS records..."
}

{
  "type": "complete",
  "result": {
    // ... complete analysis result
  }
}
```

## Error Handling

### Error Response Format
```json
{
  "error": {
    "code": "INVALID_URL",
    "message": "The provided URL is not valid",
    "details": {
      "url": "invalid-url",
      "reason": "Missing protocol"
    }
  },
  "timestamp": "2025-01-01T12:00:00Z",
  "request_id": "uuid-string"
}
```

### Common Error Codes

| Code | Description | HTTP Status |
|------|-------------|-------------|
| `INVALID_URL` | URL format is invalid | 400 |
| `URL_TIMEOUT` | URL analysis timed out | 408 |
| `API_KEY_MISSING` | Required API key not configured | 401 |
| `RATE_LIMIT_EXCEEDED` | Too many requests | 429 |
| `EXTERNAL_API_ERROR` | External service unavailable | 503 |
| `INTERNAL_ERROR` | Unexpected server error | 500 |

## SDK Examples

### Python
```python
import requests

# Smart Shield analysis
response = requests.post(
    "http://localhost:8000/smart-shield",
    json={"url": "https://example.com"}
)
result = response.json()
print(f"Safety Rating: {result['overall_safety_rating']}")
```

### JavaScript
```javascript
// Comprehensive analysis
const response = await fetch('http://localhost:8000/comprehensive-analyze', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    url: 'https://example.com',
    pro_addon: true
  })
});

const result = await response.json();
console.log('Risk Level:', result.risk_level);
```

### cURL
```bash
# Safe Browsing check
curl -X POST http://localhost:8000/safe-browsing-check \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com"}'
```

## Testing

### Test URLs
For testing purposes, use these Google-provided test URLs:

**Safe URLs:**
- `https://www.google.com`
- `https://www.github.com`

**Malware Test:**
- `http://malware.testing.google.test/testing/malware/`

**Social Engineering Test:**
- `http://testsafebrowsing.appspot.com/s/phishing.html`

### Response Time Expectations

| Endpoint | Expected Time | Cache Hit Time |
|----------|---------------|----------------|
| Smart Shield | <1s | ~0.05s |
| Comprehensive | 10-30s | ~5-15s |
| Safe Browsing | ~0.3s | ~0.003s |

## Monitoring

### Metrics Available
- Request count by endpoint
- Response times (P50, P95, P99)
- Error rates
- Cache hit rates
- External API response times

### Health Check Monitoring
Use the `/health` endpoint for automated monitoring:

```bash
# Simple health check
curl -f http://localhost:8000/health || exit 1

# Detailed status check
curl http://localhost:8000/api-status
```

## Versioning

The API uses semantic versioning. Current version: `1.0.0`

- **Major**: Breaking changes
- **Minor**: New features, backward compatible
- **Patch**: Bug fixes

Version is included in all responses under `metadata.api_version`.

## Support

- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health