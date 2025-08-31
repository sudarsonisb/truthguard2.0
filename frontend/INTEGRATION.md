# Frontend-Backend API Integration

**Author:** Sudarson Roy Pratihar

This document describes the completed integration between the Spot-Fake frontend and the FastAPI backend.

## 🚀 Quick Start

### 1. Start the Backend Server
```bash
cd backend
python -m uvicorn spot_fake_backend.api.main:app --host 0.0.0.0 --port 8000 --reload
```

### 2. Start the Frontend Development Server
```bash
cd frontend
npm install  # Only needed on first run
npm run dev
```

### 3. Access the Application
- **Frontend:** http://localhost:5173 (or the port shown by Vite)
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

## 📋 Available Interfaces

### Simple Integration (Recommended for Testing)
- Direct API testing interface
- Real-time API health monitoring
- Quick scan mode selection
- Comprehensive results display

### Wizard Interface (Full User Experience)
- 4-step guided scan process
- Multiple scan types (Smart Shield / Insight Shield)
- Pro Add-on options
- User feedback collection

## 🔗 API Endpoints Integrated

### Primary Analysis Endpoints
- **`POST /smart-shield`** - Ultra-fast analysis (<1s)
- **`POST /comprehensive-analyze`** - Deep analysis (10-30s)  
- **`POST /analyze`** - Standard multi-step analysis
- **`POST /safe-browsing-check`** - Google Safe Browsing check

### Batch and Utility Endpoints
- **`POST /batch-analyze`** - Multiple URL analysis
- **`GET /health`** - API health check
- **`GET /api-status`** - Detailed configuration status
- **`WS /ws/progress`** - Real-time progress updates

## 🛠️ API Client Features

The enhanced `scanApi.js` includes:

### Core Functions
- `smartShieldScan(url, context)` - Smart Shield analysis
- `comprehensiveAnalyze(url, context)` - Comprehensive analysis
- `analyzeUrl(url, context)` - Standard analysis
- `safeBrowsingCheck(url)` - Safe Browsing check
- `batchAnalyze(urls)` - Batch processing
- `healthCheck()` - API health verification
- `apiStatus()` - Configuration details

### Utility Functions
- `isValidUrl(url)` - URL validation
- `formatUrl(url)` - URL formatting
- `getRiskLevelColor(level)` - UI color mapping
- `getSafetyRatingColor(rating)` - Safety color mapping
- `createProgressWebSocket(callbacks)` - WebSocket setup

### Enhanced Features
- **Timeout Handling:** Configurable timeouts per endpoint
- **Error Management:** Comprehensive error handling and user-friendly messages
- **Response Validation:** Automatic API response validation
- **Legacy Support:** Backward compatibility with existing code

## 🎨 Frontend Components

### Updated Components
1. **`ScannerForm.jsx`** - Enhanced with multiple scan modes, validation, and error handling
2. **`ResultsCard.jsx`** - Comprehensive results display with security indicators, analysis steps, and recommendations
3. **`SpotTheFakeApp.jsx`** - Full wizard integration with real-time scanning
4. **`SimpleIntegration.jsx`** - Direct API testing interface
5. **`App.jsx`** - Navigation between interfaces

### Component Features
- **Real-time Loading States:** Spinner animations and progress indicators
- **Error Handling:** User-friendly error messages and retry options
- **Responsive Design:** Mobile-first responsive layout
- **Accessibility:** ARIA labels and keyboard navigation
- **Color-coded Results:** Risk levels and safety ratings with visual indicators

## 🔒 Security Features

### CORS Configuration
The backend includes CORS middleware to allow frontend connections:
```javascript
// Frontend can connect from any origin (configure for production)
allow_origins: ["*"]
```

### API Security
- Input validation and sanitization
- Request timeout protection
- Error message sanitization
- Rate limiting ready (configurable)

## 📊 Analysis Types

### Smart Shield (⚡ <1s)
- **Purpose:** Ultra-fast safety checks
- **Methods:** Caching, rule-based detection, Safe Browsing
- **Use Case:** Quick decisions, real-time protection

### Insight Shield (🔍 10-30s)
- **Purpose:** Comprehensive threat analysis
- **Methods:** WHOIS, DNS, SSL, Safe Browsing, AI analysis
- **Use Case:** Deep investigation, detailed reports

### Pro Add-on (🤖 Optional)
- **Purpose:** AI-powered explanations
- **Methods:** Gemini 2.5 Pro LLM reasoning
- **Use Case:** Human-readable threat analysis

## 🧪 Testing

### Test URLs
**Safe URLs:**
- google.com
- github.com  
- wikipedia.org

**Google's Official Test URLs:**
- malware.testing.google.test/testing/malware/
- phishing.testing.google.test/testing/phishing/

### API Health Check
The frontend automatically checks:
- ✅ API connectivity
- ✅ Gemini AI configuration
- ✅ Safe Browsing setup  
- ✅ WHOIS analysis availability

## 🐛 Troubleshooting

### Common Issues

**1. API Connection Failed**
- Verify backend server is running on port 8000
- Check CORS configuration
- Ensure no firewall blocking

**2. Gemini API Errors**  
- Verify `GEMINI_API_KEY` in backend `.env`
- Check API key permissions
- Ensure billing is enabled

**3. Safe Browsing Errors**
- Verify `SAFE_BROWSING_API_KEY` in backend `.env`
- Check Safe Browsing API is enabled in Google Cloud
- Verify API quotas

**4. Slow Response Times**
- Check network connectivity
- Verify DNS resolution
- Monitor backend logs for bottlenecks

### Debug Mode
Enable debug logging by setting `DEBUG_MODE=True` in backend configuration.

## 🚀 Production Deployment

### Frontend Build
```bash
npm run build
# Serve from dist/ directory
```

### Backend Configuration
- Set specific CORS origins
- Enable rate limiting
- Configure proper logging
- Set up SSL/TLS
- Use production WSGI server

### Environment Variables
Ensure all required environment variables are set:
- `GEMINI_API_KEY`
- `SAFE_BROWSING_API_KEY`
- `CORS_ORIGINS` (specific domains)
- `DEBUG_MODE=False`

## 📈 Performance Optimizations

### Frontend
- **Code Splitting:** Lazy loading of components
- **Caching:** API response caching
- **Debouncing:** Input validation debouncing
- **Compression:** Gzip/Brotli compression

### Backend
- **Caching:** In-memory caching (5-minute TTL)
- **Async Processing:** Non-blocking I/O operations  
- **Connection Pooling:** HTTP client connection reuse
- **Rate Limiting:** Request throttling

## 📖 API Documentation

Full interactive API documentation is available at:
**http://localhost:8000/docs**

This includes:
- Complete endpoint specifications
- Request/response schemas
- Interactive testing interface
- Authentication requirements
- Rate limiting information