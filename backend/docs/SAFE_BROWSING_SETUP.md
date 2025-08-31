# Google Safe Browsing API Integration Guide
**Author: Sudarson Roy Pratihar**

## Overview

This FastAPI URL Safety Analyzer now integrates with **Google Safe Browsing API v4** for real-time URL threat detection. This document explains how to set up and configure the Safe Browsing API integration for enhanced malware, phishing, and unwanted software detection.

## Prerequisites

1. **Google Cloud Account**: You need access to Google Cloud Console
2. **Safe Browsing API Key**: Obtain your API key from [Google Cloud Console](https://console.cloud.google.com/)
3. **API Quota**: Ensure adequate quota for Safe Browsing API requests

## Setup Instructions

### Step 1: Enable Safe Browsing API

1. Visit [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Navigate to **APIs & Services** > **Library**
4. Search for "Safe Browsing API" 
5. Click **Enable** to activate the API

### Step 2: Create API Key

1. Go to **APIs & Services** > **Credentials**
2. Click **Create Credentials** > **API Key**
3. Copy the generated API key
4. (Optional) Click **Restrict Key** to limit usage to Safe Browsing API only

### Step 3: Configure Environment Variables

1. **Edit the `.env` file** in the backend config directory:
   ```bash
   cd PROJECT_ROOT/backend/config
   nano .env
   ```

2. **Update your API key**:
   ```env
   # Replace 'your_safe_browsing_api_key_here' with your actual API key
   SAFE_BROWSING_API_KEY=AIzaSyYourActualSafeBrowsingAPIKeyHere
   SAFE_BROWSING_BASE_URL=https://safebrowsing.googleapis.com/v4
   ```

3. **Save and close** the file

### Step 4: Verify Integration

Run the verification script:
```bash
python3 -c "
from src.spot_fake_backend.utils.safe_browsing import SafeBrowsingConfig
config = SafeBrowsingConfig()
print(f'Safe Browsing Configured: {config.is_configured()}')
print(f'API Key Present: {bool(config.api_key and config.api_key != \"your_safe_browsing_api_key_here\")}')
"
```

## API Integration Features

### Smart Shield Integration

Safe Browsing is integrated into the **Smart Shield** endpoint for ultra-fast threat detection:

- **Cache-First**: Checks in-memory cache before API calls
- **Fast Response**: Cached results return in <0.1s
- **High Priority**: Safe Browsing threats override other analysis
- **Automatic Fallback**: Continues analysis if API is unavailable

### Comprehensive Analysis

Safe Browsing is included in the **comprehensive-analyze** endpoint:

- **Parallel Processing**: Runs alongside DNS, SSL, and WHOIS checks
- **LLM Integration**: Results fed into Gemini 2.5 Pro for enhanced analysis
- **Risk Assessment**: Influences overall risk level calculation
- **Detailed Reporting**: Full threat details in response

### Dedicated Endpoint

A dedicated **/safe-browsing-check** endpoint provides:

- **Direct API Access**: Pure Safe Browsing results
- **Debugging**: Useful for testing API configuration
- **Raw Data**: Unprocessed API responses for analysis

## Threat Detection Categories

The Safe Browsing API detects these threat types:

### MALWARE
- Sites that distribute malicious software
- Drive-by downloads
- Trojan and virus distribution

### SOCIAL_ENGINEERING
- Phishing sites
- Fake login pages
- Social engineering attacks

### UNWANTED_SOFTWARE
- Sites distributing unwanted applications
- Potentially unwanted programs (PUPs)
- Deceptive software downloads

### POTENTIALLY_HARMFUL_APPLICATION
- Mobile apps with harmful behavior
- Applications with privacy violations
- Suspicious mobile content

## Performance Characteristics

### Response Times
- **Cache Hit**: ~0.05s (in-memory cache)
- **API Call**: ~0.3-0.8s (fresh request)
- **Cache TTL**: 5 minutes (configurable)

### Rate Limits
- **Default Quota**: 10,000 requests/day
- **Burst Rate**: 100 requests/minute
- **Error Handling**: Graceful degradation on quota exceeded

### Caching Strategy
- **In-Memory Cache**: 5-minute TTL for all results
- **Safe URLs**: Cached to reduce API calls
- **Threat URLs**: Cached but with shorter TTL for accuracy

## API Usage Examples

### Direct Safe Browsing Check
```bash
curl -X POST "http://localhost:8000/safe-browsing-check" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com"}'
```

### Smart Shield with Safe Browsing
```bash
curl -X POST "http://localhost:8000/smart-shield" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://suspicious-site.com"}'
```

### Comprehensive Analysis
```bash
curl -X POST "http://localhost:8000/comprehensive-analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com"}'
```

## Response Format

### Safe Browsing Result Structure
```json
{
  "url": "https://example.com",
  "safe": true,
  "threats": [],
  "threat_types": [],
  "cache_hit": false,
  "response_time": 0.234,
  "api_configured": true,
  "error": null
}
```

### Threat Detection Response
```json
{
  "url": "https://malicious-site.com",
  "safe": false,
  "threats": [
    {
      "threatType": "MALWARE",
      "platformType": "ANY_PLATFORM",
      "threatEntryType": "URL"
    }
  ],
  "threat_types": ["MALWARE"],
  "cache_hit": false,
  "response_time": 0.456,
  "api_configured": true,
  "error": null
}
```

## Configuration Options

### Environment Variables

| Variable | Description | Default Value | Required |
|----------|-------------|---------------|----------|
| `SAFE_BROWSING_API_KEY` | Google Safe Browsing API key | `your_safe_browsing_api_key_here` | ✅ Yes |
| `SAFE_BROWSING_BASE_URL` | Safe Browsing API endpoint | `https://safebrowsing.googleapis.com/v4` | ⚪ No |

### Client Configuration

```python
from spot_fake_backend.utils.safe_browsing import SafeBrowsingClient, SafeBrowsingConfig

# Custom configuration
config = SafeBrowsingConfig()
config.api_key = "your-api-key"
config.client_id = "your-app-name"

# Initialize client
client = SafeBrowsingClient(config)
```

## Error Handling

### Common Errors

#### API Key Issues
- **401 Unauthorized**: Invalid API key
- **403 Forbidden**: API not enabled or quota exceeded
- **Solution**: Verify API key and check quotas in Google Cloud Console

#### Network Issues
- **Timeout**: API request timeout (10s default)
- **Connection Error**: Cannot reach Safe Browsing API
- **Solution**: Check network connectivity and firewall settings

#### Quota Exceeded
- **429 Rate Limited**: Too many requests
- **Solution**: Wait before retrying or increase quota

### Graceful Degradation

When Safe Browsing API is unavailable:
- Analysis continues with other methods
- Results marked with `"api_configured": false`
- Fallback recommendations provided
- No impact on overall service availability

## Security Considerations

### API Key Security
- ✅ **DO**: Store API key in environment variables
- ✅ **DO**: Use different keys for development and production
- ✅ **DO**: Regularly rotate API keys
- ❌ **DON'T**: Commit API keys to version control
- ❌ **DON'T**: Share API keys in plain text

### Privacy
- URLs are sent to Google Safe Browsing API
- Google's privacy policy applies to API usage
- Consider data residency requirements
- No URLs are permanently stored by this application

### Production Deployment
- Use API key restrictions in Google Cloud Console
- Monitor API usage and quotas
- Implement proper logging and alerting
- Consider backup threat intelligence sources

## Monitoring and Metrics

### Health Checks

The API provides health check endpoints that include Safe Browsing status:

```bash
# Basic health check
curl http://localhost:8000/health

# Detailed API status
curl http://localhost:8000/api-status
```

### Key Metrics to Monitor

1. **API Availability**: Successful vs failed requests
2. **Response Times**: Cache hits vs API calls
3. **Quota Usage**: Remaining daily quota
4. **Threat Detection Rate**: Percentage of URLs flagged
5. **Cache Hit Rate**: Efficiency of caching strategy

## Troubleshooting

### Verification Steps

1. **Check API Configuration**:
   ```bash
   python3 -c "
   from src.spot_fake_backend.utils.safe_browsing import SafeBrowsingConfig
   config = SafeBrowsingConfig()
   print('API Key Configured:', config.is_configured())
   print('Base URL:', config.base_url)
   "
   ```

2. **Test API Connectivity**:
   ```bash
   curl -X POST "http://localhost:8000/safe-browsing-check" \
        -H "Content-Type: application/json" \
        -d '{"url": "http://malware.testing.google.test/testing/malware/"}'
   ```

3. **Check Server Logs**:
   ```bash
   # Look for Safe Browsing API errors in logs
   tail -f /var/log/spot-fake-api.log | grep -i "safe.browsing"
   ```

### Test URLs

Google provides test URLs for Safe Browsing API testing:

#### Malware Test URL
```
http://malware.testing.google.test/testing/malware/
```

#### Phishing Test URL
```
http://phishing.testing.google.test/testing/phishing/
```

#### Unwanted Software Test URL
```
http://unwanteds.testing.google.test/testing/unwanted/
```

**Note**: These URLs are safe for testing and will trigger appropriate threat responses.

## Best Practices

### Development
- Use test URLs for development and testing
- Implement proper error handling for API failures
- Cache results to minimize API calls
- Monitor quota usage during development

### Production
- Set up monitoring and alerting
- Use API key restrictions
- Implement circuit breakers for API failures
- Regular health checks and testing

### Performance Optimization
- Leverage caching effectively
- Batch similar requests when possible
- Implement exponential backoff for retries
- Monitor and optimize cache hit rates

---

## Related Documentation

- [Gemini 2.5 Pro Setup](./GEMINI_SETUP.md)
- [Environment Configuration](./ENVIRONMENT_SETUP.md)
- [API Documentation](./API_DOCUMENTATION.md)
- [Testing Guide](./TESTING.md)