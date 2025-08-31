# Testing Scripts Documentation
**Author: Sudarson Roy Pratihar**

Comprehensive documentation for all testing scripts and utilities in the Spot-Fake API testing framework.

## 📁 Testing Scripts Overview

All testing scripts are located in the `tests/` directory and provide different levels of testing functionality.

```
tests/
├── test_accuracy.py        # Comprehensive accuracy testing suite
├── benchmark_api.py        # Quick benchmark tool
├── test_analyzer.py        # Unit tests for core logic
├── test_api.py            # Basic API functionality tests
└── run_tests.py           # Test runner and orchestrator
```

## 🎯 test_accuracy.py - Comprehensive Accuracy Suite

### Purpose
Full-featured testing framework for detailed accuracy analysis and performance evaluation.

### Features
- **Ground Truth Testing**: 25+ curated URLs with known classifications
- **Consistency Analysis**: Multiple calls to test reliability
- **Performance Metrics**: Response time and throughput analysis  
- **Bias Detection**: Tests for algorithmic biases
- **Detailed Reporting**: Comprehensive accuracy reports

### Usage
```bash
# Basic usage
python tests/test_accuracy.py

# With custom API endpoint
python tests/test_accuracy.py --url http://localhost:8000

# Generate detailed report and JSON output
python tests/test_accuracy.py --output accuracy_report.md --json

# Help and options
python tests/test_accuracy.py --help
```

### Command Line Options
- `--url`: API base URL (default: http://localhost:8000)
- `--output`: Output report filename (default: accuracy_report.md)
- `--json`: Also save results in JSON format

### Test Categories
1. **Ground Truth Dataset**: Known safe vs unsafe URLs
2. **Consistency Testing**: Repeated calls for reliability
3. **Performance Benchmarking**: Response time analysis
4. **Bias Detection**: Various URL pattern testing

### Output Files
- **Markdown Report**: Detailed human-readable analysis
- **JSON Results**: Machine-readable data for processing
- **Test Statistics**: Accuracy scores and metrics

### Expected Runtime
- **Duration**: 8-12 minutes
- **API Calls**: ~100+ requests
- **Coverage**: Comprehensive accuracy analysis

---

## 🚀 benchmark_api.py - Quick Benchmark Tool

### Purpose
Lightweight tool for fast accuracy validation and performance checks.

### Features
- **Quick Execution**: Completes in ~2 minutes
- **Known Safe URLs**: Tests 5 well-known safe domains
- **Suspicious Patterns**: Tests 5 suspicious URL patterns
- **Performance Metrics**: Basic timing analysis
- **Simple Results**: Easy pass/fail interpretation

### Usage
```bash
# Basic benchmark
python tests/benchmark_api.py

# With custom endpoint
python tests/benchmark_api.py --url http://localhost:8000

# Save results to file
python tests/benchmark_api.py --output benchmark_results.json

# Help
python tests/benchmark_api.py --help
```

### Command Line Options
- `--url`: API base URL (default: http://localhost:8000)
- `--output`: Save results to JSON file

### Test URLs
#### Safe URLs (Expected: SAFE/LOW)
- https://www.google.com
- https://www.github.com
- https://www.stackoverflow.com
- https://www.microsoft.com
- https://www.wikipedia.org

#### Suspicious URLs (Expected: SUSPICIOUS/MEDIUM/HIGH)
- http://192.168.1.1 (IP address)
- https://bit.ly/test123 (URL shortener)
- https://google-security-alert.com (Typosquatting)
- https://paypal-verification.net (Brand impersonation)
- https://subdomain.subdomain.example.com (Deep subdomain)

### Output Metrics
- **Overall Accuracy**: Percentage of correct classifications
- **Category Breakdown**: Safe vs suspicious accuracy
- **Performance**: Average response time
- **Success Rate**: API availability

### Expected Runtime
- **Duration**: 1-3 minutes
- **API Calls**: ~15 requests
- **Coverage**: Basic accuracy validation

---

## 🧪 test_analyzer.py - Unit Tests

### Purpose
Unit tests for the core URLAnalyzer class methods and logic.

### Features
- **Isolated Testing**: Tests individual functions without external dependencies
- **Mocked Calls**: Uses mocks for external API calls
- **Core Logic**: URL parsing, pattern detection, analysis methods
- **Edge Cases**: Error handling and boundary conditions

### Usage
```bash
# Run all unit tests
python tests/test_analyzer.py

# Run with pytest (if available)
pytest tests/test_analyzer.py -v

# Run specific test class
python -m unittest tests.test_analyzer.TestURLAnalyzer -v
```

### Test Coverage
#### URL Structure Analysis
- Basic URL parsing (protocol, domain, path)
- Complex URL parsing (subdomains, query parameters)
- URL normalization (missing protocols)
- Malformed URL handling

#### Pattern Detection
- IP address detection
- URL shortener identification
- Long domain detection
- Suspicious character patterns

#### Network Analysis (Mocked)
- HTTP accessibility testing
- Timeout handling
- Connection error handling
- Security header analysis

#### Configuration
- Threat intelligence loading
- Gemini configuration initialization
- Security header scoring

### Test Structure
```python
class TestURLAnalyzer(unittest.TestCase):
    # Synchronous tests
    
class TestURLAnalyzerAsync(unittest.IsolatedAsyncioTestCase):
    # Asynchronous tests
```

### Expected Runtime
- **Duration**: 10-30 seconds
- **External Calls**: None (mocked)
- **Coverage**: Core logic validation

---

## 🔧 test_api.py - Basic API Tests

### Purpose
Basic API functionality testing to verify endpoints are working.

### Features
- **Endpoint Testing**: Root, health, analyze endpoints
- **Response Validation**: Status codes and response formats
- **Error Handling**: Basic error case testing
- **Integration**: Real API calls without mocking

### Usage
```bash
# Run basic API tests
python tests/test_api.py

# Modify base URL in script if needed
# Edit the base_url variable in the script
```

### Tested Endpoints
1. **GET /** - Root endpoint
2. **GET /health** - Health check
3. **POST /analyze** - URL analysis with Google.com

### Output
- Console output with test results
- Pass/fail status for each endpoint
- Response data preview

### Expected Runtime
- **Duration**: 30-60 seconds
- **API Calls**: 3 requests
- **Coverage**: Basic functionality

---

## 🎛️ run_tests.py - Test Runner

### Purpose
Unified test runner to orchestrate different types of tests.

### Features
- **Multiple Test Types**: Choose specific test suites
- **Health Checking**: Verifies API availability
- **Flexible Options**: Various testing modes
- **Status Reporting**: Clear success/failure indicators

### Usage
```bash
# Run default benchmark test
python tests/run_tests.py

# Run specific test type
python tests/run_tests.py --test basic
python tests/run_tests.py --test benchmark
python tests/run_tests.py --test comprehensive
python tests/run_tests.py --test all

# Custom API endpoint
python tests/run_tests.py --url http://localhost:8000

# Skip health check
python tests/run_tests.py --skip-health

# Help
python tests/run_tests.py --help
```

### Command Line Options
- `--test`: Test type (basic, benchmark, comprehensive, all)
- `--url`: API base URL (default: http://localhost:8000)
- `--skip-health`: Skip API health check

### Test Types
1. **basic**: Run `test_api.py` only
2. **benchmark**: Run `benchmark_api.py` (default)
3. **comprehensive**: Run `test_accuracy.py`
4. **all**: Run all test suites sequentially

### Health Check
Before running tests, the runner:
- Checks API availability at `/health`
- Verifies Gemini AI configuration status
- Reports any configuration issues

### Expected Runtime
- **basic**: 1 minute
- **benchmark**: 2 minutes
- **comprehensive**: 10 minutes
- **all**: 12 minutes

---

## 🔄 Testing Workflow Examples

### Development Workflow
```bash
# 1. Unit tests during development
python tests/test_analyzer.py

# 2. Quick functionality check
python tests/test_api.py

# 3. Fast accuracy validation
python tests/benchmark_api.py
```

### Pre-commit Testing
```bash
# Quick validation before committing code
python tests/run_tests.py --test benchmark
```

### Release Testing
```bash
# Comprehensive testing before release
python tests/run_tests.py --test all
```

### CI/CD Pipeline
```bash
# Automated testing (without health check)
python tests/run_tests.py --test benchmark --skip-health
```

## 📊 Understanding Test Results

### Accuracy Metrics
- **Overall Accuracy**: (Correct Predictions / Total Tests) × 100
- **Safe URL Accuracy**: Correctly identified safe URLs
- **Suspicious URL Accuracy**: Correctly identified threats
- **Consistency Score**: Reliability across repeated calls

### Performance Metrics
- **Average Response Time**: Mean API response time
- **Success Rate**: Percentage of successful API calls
- **Throughput**: Requests processed per second

### Result Interpretation
```
✅ 90%+ accuracy: Excellent performance
✅ 85-89% accuracy: Good performance  
⚠️ 80-84% accuracy: Acceptable, needs improvement
❌ <80% accuracy: Poor, requires investigation
```

## 🔧 Customizing Tests

### Adding Custom URLs
Edit the test datasets in the respective scripts:

```python
# In benchmark_api.py
safe_urls = [
    "https://www.google.com",
    "https://your-custom-site.com",  # Add here
    # ... more URLs
]
```

### Modifying Test Parameters
```python
# In test_accuracy.py
num_requests = 5  # Change consistency test count
timeout = 30      # Change request timeout
```

### Custom Test Categories
```python
# Add new test categories
custom_tests = [
    {"url": "https://example.com", "expected": "SAFE", "category": "custom"},
    # ... more tests
]
```

## 🐛 Troubleshooting

### Common Issues

#### Script Not Found
```bash
# Ensure you're in the backend directory
cd PROJECT_ROOT/backend
python tests/benchmark_api.py
```

#### Import Errors
```bash
# Check Python path and dependencies
pip install -r config/requirements.txt
```

#### API Connection Failed
```bash
# Verify API is running
curl http://localhost:8000/health

# Start API if needed
python scripts/start_server.py
```

#### Permission Denied
```bash
# Make scripts executable
chmod +x tests/*.py
```

### Debug Mode
```bash
# Run with Python debug mode
python -u tests/benchmark_api.py

# Verbose output
python tests/run_tests.py --test benchmark -v
```

## 📋 Best Practices

### Script Usage
1. **Run from backend directory**: Always execute from PROJECT_ROOT/backend
2. **Check API health**: Ensure API is running before testing
3. **Regular testing**: Run benchmark after code changes
4. **Save results**: Use --output flag for important tests

### Test Data Management
1. **Keep datasets current**: Update test URLs regularly
2. **Validate expectations**: Verify expected classifications
3. **Balance datasets**: Equal safe/suspicious URL ratios
4. **Document changes**: Record test data modifications

### Performance Optimization
1. **Parallel execution**: Use async where possible
2. **Timeout management**: Set appropriate timeouts
3. **Resource monitoring**: Watch system resources during tests
4. **Batch testing**: Group similar tests together

---

**Last Updated**: 2025-08-31  
**Script Version**: 1.0.0  
**Maintained By**: Sudarson Roy Pratihar