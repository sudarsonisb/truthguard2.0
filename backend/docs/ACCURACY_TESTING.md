# API Accuracy Testing Guide
**Author: Sudarson Roy Pratihar**

This guide provides comprehensive instructions for testing the accuracy and performance of the Spot-Fake URL Safety Analyzer API.

## 🎯 Testing Overview

API accuracy testing is crucial for evaluating how well the system performs in real-world scenarios. Our testing framework covers multiple dimensions:

- **Ground Truth Validation**: Testing against known safe/unsafe URLs
- **Consistency Testing**: Ensuring reliable results across multiple calls
- **Performance Benchmarking**: Measuring response times and throughput
- **Bias Detection**: Identifying potential biases in analysis
- **Edge Case Handling**: Testing unusual or malformed inputs

## 🛠️ Available Testing Tools

### 1. Comprehensive Accuracy Suite (`test_accuracy.py`)

The full-featured testing framework that provides detailed analysis:

```bash
# Run complete accuracy test suite
python tests/test_accuracy.py

# Test against specific API endpoint
python tests/test_accuracy.py --url http://localhost:8000

# Save detailed report
python tests/test_accuracy.py --output accuracy_report.md --json
```

**Features:**
- Ground truth dataset testing (25+ URLs)
- Consistency analysis across multiple calls
- Performance metrics and timing analysis
- Bias detection across different URL types
- Detailed reporting with recommendations

### 2. Quick Benchmark Tool (`benchmark_api.py`)

Lightweight tool for quick accuracy checks:

```bash
# Run quick benchmark
python tests/benchmark_api.py

# Test specific endpoint and save results
python tests/benchmark_api.py --url http://localhost:8000 --output benchmark_results.json
```

**Features:**
- Fast execution (completes in ~2 minutes)
- Known safe URLs testing (5 URLs)
- Suspicious pattern testing (5 URLs)
- Basic performance metrics
- Simple pass/fail analysis

### 3. Manual Testing Scripts

For targeted testing of specific scenarios:

```bash
# Test basic API functionality
python tests/test_api.py

# Test specific URLs
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://example.com", "context": "Manual test"}'
```

## 📊 Testing Datasets

### Ground Truth Dataset

Our testing uses curated datasets with known classifications:

#### Safe URLs (Expected: SAFE/LOW)
- **Search Engines**: google.com, bing.com
- **Developer Platforms**: github.com, stackoverflow.com
- **Enterprise Sites**: microsoft.com, apple.com
- **Information Sites**: wikipedia.org
- **Social Media**: reddit.com, linkedin.com
- **E-commerce**: amazon.com

#### Suspicious URLs (Expected: SUSPICIOUS/MEDIUM/HIGH)
- **IP Addresses**: `http://192.168.1.1`
- **URL Shorteners**: `https://bit.ly/randomstring`
- **Deep Subdomains**: `subdomain.subdomain.example.com`
- **Typosquatting**: `google-security-alert.com`
- **Brand Impersonation**: `paypal-verification.net`
- **Random Domains**: Long random character sequences

### Test Categories

1. **Domain Reputation**: Well-known vs unknown domains
2. **URL Structure**: Normal vs suspicious patterns
3. **Protocol Security**: HTTPS vs HTTP
4. **Geographic Diversity**: Different ccTLDs (.com, .org, .uk, .de)
5. **Edge Cases**: Malformed URLs, localhost, non-HTTP protocols

## 🎛️ Accuracy Metrics

### Primary Metrics

1. **Overall Accuracy**: Percentage of correct classifications
   - **Target**: ≥85% for production readiness
   - **Formula**: (Correct Predictions / Total Tests) × 100

2. **Precision**: Accuracy of positive predictions
   - **Safe Precision**: True Safe / (True Safe + False Safe)
   - **Suspicious Precision**: True Suspicious / (True Suspicious + False Suspicious)

3. **Recall**: Coverage of actual positives
   - **Safe Recall**: True Safe / (True Safe + False Suspicious)
   - **Suspicious Recall**: True Suspicious / (True Suspicious + False Safe)

4. **F1 Score**: Harmonic mean of precision and recall
   - **Formula**: 2 × (Precision × Recall) / (Precision + Recall)

### Performance Metrics

1. **Response Time**
   - **Single URL**: Target ≤3 seconds
   - **Batch Analysis**: Target ≤10 seconds for 10 URLs
   - **95th Percentile**: ≤5 seconds

2. **Throughput**
   - **Requests/Second**: Target ≥5 RPS
   - **Concurrent Users**: Support for 50+ simultaneous requests

3. **Reliability**
   - **Uptime**: Target 99.5%
   - **Success Rate**: Target ≥99%
   - **Error Rate**: Target ≤1%

### Consistency Metrics

1. **Repeatability**: Same result for same input
   - **Target**: ≥95% consistency across 5 repeated calls

2. **Stability**: Performance across time
   - **Variance**: Response time variance ≤10%

## 🔍 Interpreting Test Results

### Accuracy Thresholds

#### Production Readiness Criteria
- **Overall Accuracy**: ≥85%
- **Safe URL Accuracy**: ≥90% (low false positive rate)
- **Suspicious URL Accuracy**: ≥80% (acceptable false negative rate)
- **Consistency Score**: ≥95%
- **Average Response Time**: ≤3 seconds

#### Performance Benchmarks
```
Excellent:  ≥95% accuracy, ≤2s response time
Good:       ≥90% accuracy, ≤3s response time
Acceptable: ≥85% accuracy, ≤5s response time
Poor:       <85% accuracy, >5s response time
```

### Common Issues and Solutions

#### Low Accuracy (< 85%)
**Possible Causes:**
- Insufficient training data
- Gemini API configuration issues
- Pattern detection rules need updating
- Bias in test dataset

**Solutions:**
- Review and expand pattern detection rules
- Verify Gemini API key and model configuration
- Update threat intelligence database
- Balance test dataset

#### High Response Times (> 5s)
**Possible Causes:**
- Network latency to external APIs
- Inefficient analysis algorithms
- Resource constraints
- Gemini API rate limiting

**Solutions:**
- Optimize async processing
- Implement caching mechanisms
- Scale server resources
- Review Gemini API usage patterns

#### Low Consistency (< 95%)
**Possible Causes:**
- Non-deterministic analysis logic
- External API variability
- Race conditions in async code
- Insufficient error handling

**Solutions:**
- Review algorithm determinism
- Implement result caching
- Add better error handling
- Stabilize external API calls

## 🧪 Running Custom Tests

### Creating Custom Test Cases

```python
# Custom test dataset
custom_tests = [
    {"url": "https://your-test-site.com", "expected": "SAFE", "category": "custom"},
    {"url": "https://suspicious-site.test", "expected": "SUSPICIOUS", "category": "custom"}
]

# Run with custom dataset
from tests.test_accuracy import AccuracyTestSuite
suite = AccuracyTestSuite()
# Add custom test logic here
```

### Testing Specific Scenarios

```bash
# Test only safe URLs
python -c "
from tests.benchmark_api import SimpleAPIBenchmark
benchmark = SimpleAPIBenchmark()
results = benchmark.test_known_safe_urls()
print(f'Safe URL Accuracy: {results[\"correct\"]}/{results[\"total\"]}')
"

# Test only performance
python -c "
from tests.benchmark_api import SimpleAPIBenchmark
benchmark = SimpleAPIBenchmark()
results = benchmark.test_api_performance()
print(f'Avg Response Time: {results.get(\"average_time\", 0):.2f}s')
"
```

### Continuous Testing

Set up automated testing for CI/CD:

```bash
#!/bin/bash
# test_pipeline.sh

echo "Starting API accuracy tests..."

# Start API server
python scripts/start_server.py &
API_PID=$!
sleep 10

# Wait for API to be ready
until curl -f http://localhost:8000/health; do
    echo "Waiting for API..."
    sleep 2
done

# Run quick benchmark
python tests/benchmark_api.py --output benchmark_results.json

# Check if accuracy meets threshold
ACCURACY=$(python -c "
import json
with open('benchmark_results.json') as f:
    data = json.load(f)
    print(data['summary']['accuracy_percentage'])
")

if (( $(echo "$ACCURACY >= 85" | bc -l) )); then
    echo "✅ Accuracy test passed: $ACCURACY%"
    exit 0
else
    echo "❌ Accuracy test failed: $ACCURACY% (threshold: 85%)"
    exit 1
fi

# Cleanup
kill $API_PID
```

## 📈 Monitoring and Alerting

### Key Metrics to Monitor

1. **Accuracy Degradation**: Alert if accuracy drops below 80%
2. **Performance Regression**: Alert if response time exceeds 5s
3. **Error Rate Increase**: Alert if error rate exceeds 5%
4. **Gemini API Issues**: Monitor API key usage and quotas

### Automated Testing Schedule

- **Hourly**: Quick health checks
- **Daily**: Basic accuracy validation
- **Weekly**: Comprehensive accuracy testing
- **Monthly**: Full bias and performance analysis

## 🔧 Troubleshooting Test Failures

### API Connection Issues
```bash
# Check API status
curl -v http://localhost:8000/health

# Verify Gemini configuration
curl http://localhost:8000/api-status | python -m json.tool
```

### Low Accuracy Debugging
```bash
# Test with debug mode
DEBUG_MODE=True python tests/benchmark_api.py

# Check individual URL analysis
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{"url": "https://problem-url.com", "context": "Debug test"}' | \
     python -m json.tool
```

### Performance Issues
```bash
# Profile API performance
time curl -X POST "http://localhost:8000/analyze" \
          -H "Content-Type: application/json" \
          -d '{"url": "https://test-url.com", "context": "Performance test"}'

# Monitor server resources
top -p $(pgrep -f "uvicorn")
```

## 📋 Best Practices

1. **Regular Testing**: Run accuracy tests after any code changes
2. **Baseline Establishment**: Maintain baseline accuracy scores
3. **Version Comparison**: Compare accuracy across different versions
4. **Test Data Quality**: Regularly update and validate test datasets
5. **Documentation**: Document any accuracy issues and resolutions
6. **Monitoring**: Set up automated monitoring for production systems

## 🎯 Future Enhancements

- **A/B Testing**: Compare different analysis algorithms
- **Real-time Monitoring**: Live accuracy tracking in production
- **User Feedback Integration**: Incorporate user corrections
- **Machine Learning**: Automated accuracy improvement
- **Extended Datasets**: Larger and more diverse test datasets

---

**Last Updated**: 2025-08-31  
**Maintained By**: Sudarson Roy Pratihar  
**Testing Framework Version**: 1.0.0