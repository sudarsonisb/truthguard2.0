# Gemini 2.5 Pro Integration Guide
**Author: Sudarson Roy Pratihar**

## Overview

This FastAPI URL Safety Analyzer now uses Google's **Gemini 2.5 Pro** for advanced URL safety analysis. This document explains how to set up and configure the Gemini AI integration.

## Prerequisites

1. **Google Cloud Account**: You need access to Google AI Studio or Google Cloud Console
2. **Gemini API Key**: Obtain your API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
3. **Python 3.13.0**: Required for FastAPI development

## Setup Instructions

### Step 1: Get Your Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated API key

### Step 2: Configure Environment Variables

1. **Edit the `.env` file** in the backend directory:
   ```bash
   cd PROJECT_ROOT/backend
   nano .env
   ```

2. **Update your API key**:
   ```env
   # Replace 'your_gemini_api_key_here' with your actual API key
   GEMINI_API_KEY=AIzaSyYourActualAPIKeyHere
   GEMINI_MODEL=gemini-2.5-pro
   ```

3. **Save and close** the file

### Step 3: Verify Installation

Run the verification script:
```bash
python3 -c "
import fastapi_url_safety_analyzer
analyzer = fastapi_url_safety_analyzer.URLAnalyzer()
print(f'Model: {analyzer.gemini_config.model_name}')
print(f'API Configured: {analyzer.gemini_config.is_configured()}')
"
```

Expected output:
```
Model: gemini-2.5-pro
API Configured: True
```

## Configuration Options

### Environment Variables

| Variable | Description | Default Value |
|----------|-------------|---------------|
| `GEMINI_API_KEY` | Your Gemini API key | None (required) |
| `GEMINI_MODEL` | Gemini model to use | `gemini-2.5-pro` |
| `MAX_TOKENS` | Maximum response tokens | `2000` |
| `TEMPERATURE` | AI creativity (0.0-1.0) | `0.3` |
| `REQUEST_TIMEOUT` | API timeout in seconds | `45` |

### Model Options

- **gemini-2.5-pro**: Latest and most capable model (recommended)
- **gemini-1.5-pro**: Previous generation pro model
- **gemini-1.5-flash**: Faster, lighter model

## API Endpoints

### Check Gemini Status

```bash
curl http://localhost:8000/api-status
```

Response includes Gemini configuration details:
```json
{
  "gemini_ai": {
    "configured": true,
    "model": "gemini-2.5-pro",
    "max_tokens": 2000,
    "temperature": 0.3,
    "api_key_present": true
  }
}
```

### Analyze URL with Gemini

```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com", "context": "Testing Gemini"}'
```

## Features

### Gemini 2.5 Pro Analysis Capabilities

1. **Advanced Pattern Recognition**: Identifies sophisticated phishing patterns
2. **Contextual Understanding**: Analyzes URLs within broader context
3. **Technical Integration**: Combines AI insights with technical verification
4. **Risk Assessment**: Provides detailed risk analysis and recommendations

### Fallback Behavior

If Gemini is not configured or fails:
- System falls back to technical analysis only
- Provides clear error messages about Gemini status
- Continues to function with reduced AI capabilities

## Security Considerations

### API Key Protection

1. **Never commit API keys** to version control
2. **Use environment variables** only
3. **Rotate keys regularly** (recommended monthly)
4. **Monitor usage** in Google Cloud Console

### Rate Limiting

Gemini API has usage limits:
- **Free tier**: 15 requests per minute, 1,500 requests per day
- **Paid tier**: Higher limits based on billing plan

## Troubleshooting

### Common Issues

#### 1. "Gemini API analysis unavailable"
- **Cause**: API key not set or invalid
- **Solution**: Check `.env` file and verify API key

#### 2. "Rate limit exceeded"
- **Cause**: Too many API requests
- **Solution**: Wait or upgrade to paid tier

#### 3. "Model not found"
- **Cause**: Invalid model name
- **Solution**: Use `gemini-2.5-pro` or other valid model

### Debug Commands

```bash
# Check if Gemini is configured
python3 -c "
import os
from dotenv import load_dotenv
load_dotenv()
print(f'API Key set: {bool(os.getenv(\"GEMINI_API_KEY\"))}')
print(f'Model: {os.getenv(\"GEMINI_MODEL\", \"Not set\")}')
"

# Test API connectivity
curl http://localhost:8000/api-status | python3 -m json.tool
```

## Performance Optimization

### Response Time

- **Temperature**: Lower values (0.1-0.3) for faster, more consistent responses
- **Max Tokens**: Reduce for faster responses if detailed analysis isn't needed
- **Timeout**: Adjust based on your network conditions

### Cost Optimization

- **Batch Processing**: Use `/batch-analyze` for multiple URLs
- **Caching**: Results are timestamped for potential caching implementation
- **Fallback Strategy**: Technical analysis continues even if Gemini fails

## Monitoring and Logging

### Health Checks

- **Health Endpoint**: `/health` includes Gemini status
- **API Status**: `/api-status` provides detailed configuration
- **Console Logging**: Gemini errors are logged to console

### Usage Tracking

Monitor your Gemini usage in:
- [Google Cloud Console](https://console.cloud.google.com)
- [Google AI Studio](https://makersuite.google.com)

## Support

For issues related to:
- **Gemini API**: [Google AI Studio Support](https://developers.generativeai.google)
- **Application Setup**: Check the main README.md
- **Technical Issues**: Review bug fix log and console output