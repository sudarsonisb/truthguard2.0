# Environment Setup Guide
**Author: Sudarson Roy Pratihar**

This guide provides detailed instructions for setting up the environment configuration for the FastAPI URL Safety Analyzer.

## 🔧 Quick Setup

### 1. Create Environment File
```bash
# Navigate to the backend directory
cd backend

# Copy the sample environment file
cp .env.sample .env
```

### 2. Configure API Keys
Edit the `.env` file and replace placeholder values with your actual configuration:

```bash
# Open the environment file in your preferred editor
nano .env
# or
vim .env
# or
code .env
```

## 🔑 API Key Configuration

### Google Gemini API Key Setup

1. **Get Your API Key:**
   - Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Sign in with your Google account
   - Click "Create API Key"
   - Copy the generated API key

2. **Configure the API Key:**
   ```bash
   # Replace 'your_gemini_api_key_here' with your actual API key
   GEMINI_API_KEY=AIzaSyBxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

3. **Verify API Key Format:**
   - Should start with `AIzaSy`
   - Should be approximately 39 characters long
   - Contains alphanumeric characters

## 📋 Configuration Reference

### Core Settings

| Variable | Description | Default Value | Required |
|----------|-------------|---------------|----------|
| `GEMINI_API_KEY` | Google Gemini API authentication key | `your_gemini_api_key_here` | ✅ Yes |
| `GEMINI_MODEL` | Gemini model version to use | `gemini-2.5-pro` | ✅ Yes |
| `GEMINI_BASE_URL` | Gemini API base endpoint | `https://generativelanguage.googleapis.com/v1beta` | ⚪ No |

**Note**: The `GEMINI_BASE_URL` is automatically configured for standard Google Generative AI keys. For VertexAI unrestricted keys, the current setup should work without modification.

### API Configuration

| Variable | Description | Default Value | Required |
|----------|-------------|---------------|----------|
| `MAX_TOKENS` | Maximum tokens for AI responses | `2000` | ⚪ No |
| `REQUEST_TIMEOUT` | API request timeout in seconds | `45` | ⚪ No |
| `TEMPERATURE` | AI response creativity (0.0-1.0) | `0.3` | ⚪ No |

### Application Settings

| Variable | Description | Default Value | Required |
|----------|-------------|---------------|----------|
| `DEBUG_MODE` | Enable debug logging | `False` | ⚪ No |
| `LOG_LEVEL` | Logging verbosity level | `INFO` | ⚪ No |

### Security Configuration

| Variable | Description | Default Value | Required |
|----------|-------------|---------------|----------|
| `CORS_ORIGINS` | Allowed CORS origins | `*` | ⚪ No |
| `RATE_LIMIT_REQUESTS` | Requests per period | `100` | ⚪ No |
| `RATE_LIMIT_PERIOD` | Rate limit period in seconds | `60` | ⚪ No |

### Analysis Settings

| Variable | Description | Default Value | Required |
|----------|-------------|---------------|----------|
| `DEFAULT_RISK_LEVEL` | Default risk assessment level | `MEDIUM` | ⚪ No |
| `FALLBACK_CONFIDENCE` | Fallback confidence level | `LOW` | ⚪ No |
| `MAX_BATCH_SIZE` | Maximum URLs per batch | `10` | ⚪ No |

## 🛠️ Advanced Configuration

### Production Settings
For production environments, consider these security enhancements:

```bash
# More restrictive CORS policy
CORS_ORIGINS=https://yourdomain.com,https://app.yourdomain.com

# Enhanced security settings
DEBUG_MODE=False
LOG_LEVEL=WARNING

# Stricter rate limiting
RATE_LIMIT_REQUESTS=50
RATE_LIMIT_PERIOD=60
```

### Development Settings
For development environments:

```bash
# Development-friendly settings
DEBUG_MODE=True
LOG_LEVEL=DEBUG

# Relaxed rate limiting
RATE_LIMIT_REQUESTS=1000
RATE_LIMIT_PERIOD=60
```

## ✅ Verification

### 1. Test Configuration Loading
```bash
# Test if environment variables load correctly
python3 -c "
from dotenv import load_dotenv
import os
load_dotenv()
print('✅ Gemini API Key:', 'Configured' if os.getenv('GEMINI_API_KEY') else '❌ Missing')
print('✅ Gemini Model:', os.getenv('GEMINI_MODEL'))
"
```

### 2. Test Gemini API Connection
```bash
# Test Gemini API connectivity
python3 -c "
from dotenv import load_dotenv
load_dotenv()
from fastapi_url_safety_analyzer import URLAnalyzer
analyzer = URLAnalyzer()
print('✅ Gemini Configuration:', 'Working' if analyzer.gemini_config.is_configured() else '❌ Failed')
print('✅ Model:', analyzer.gemini_config.model_name)
"
```

### 3. Test Full Application
```bash
# Start the server and test endpoints
python3 start_server.py
```

In another terminal:
```bash
# Test the API
python3 test_api.py
```

## 🚨 Security Best Practices

### Environment File Security
- ✅ **DO**: Keep `.env` file in your `.gitignore`
- ✅ **DO**: Use different API keys for development and production
- ✅ **DO**: Regularly rotate API keys
- ❌ **DON'T**: Commit `.env` file to version control
- ❌ **DON'T**: Share API keys in plain text

### API Key Management
- Store production keys in secure environment variable systems
- Use key management services for enterprise deployments
- Monitor API usage and set up billing alerts
- Implement key rotation policies

## 🔧 Troubleshooting

### Common Issues

#### 1. Missing API Key Error
```
Error: Gemini API key not configured
```
**Solution**: Ensure `GEMINI_API_KEY` is set in your `.env` file

#### 2. Invalid API Key Format
```
Error: Invalid API key format
```
**Solution**: Verify your API key starts with `AIzaSy` and is complete

#### 3. Environment File Not Found
```
Error: .env file not found
```
**Solution**: Copy `.env.sample` to `.env` and configure it

#### 4. Permission Denied
```
Error: Permission denied accessing .env
```
**Solution**: Check file permissions: `chmod 600 .env`

#### 5. Module Import Errors
```
Error: No module named 'dotenv'
```
**Solution**: Install dependencies: `pip install -r requirements.txt`

### Debug Commands

```bash
# Check if .env file exists
ls -la .env

# Verify file permissions
ls -l .env

# Test environment loading
python3 -c "from dotenv import load_dotenv; load_dotenv(); import os; print(list(os.environ.keys()))"

# Check Gemini API connectivity
curl -H "Authorization: Bearer $(grep GEMINI_API_KEY .env | cut -d'=' -f2)" \
     "https://generativelanguage.googleapis.com/v1beta/models"
```

## 📚 Additional Resources

- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [FastAPI Environment Variables](https://fastapi.tiangolo.com/advanced/settings/)
- [Python-dotenv Documentation](https://github.com/theskumar/python-dotenv)
- [Security Best Practices](https://owasp.org/www-project-top-ten/)

## 🆘 Getting Help

If you encounter issues:

1. Check the troubleshooting section above
2. Verify your environment configuration
3. Test with minimal configuration
4. Check the application logs
5. Consult the API documentation

For additional support, ensure you have:
- Python 3.13.0 installed
- All dependencies from `requirements.txt`
- Valid Gemini API key
- Proper file permissions on `.env`