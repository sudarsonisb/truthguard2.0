#!/usr/bin/env python3
"""
Accuracy Testing Framework for Spot-Fake API
Author: Sudarson Roy Pratihar

Comprehensive testing framework to evaluate the accuracy of URL safety analysis
including ground truth validation, performance metrics, and bias detection.
"""

import sys
import os
import asyncio
import json
import time
import statistics
from typing import Dict, List, Tuple, Any
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import requests
import pytest
from spot_fake_backend.core.analyzer import URLAnalyzer
from spot_fake_backend.models.requests import URLAnalysisRequest


class AccuracyTestSuite:
    """Comprehensive accuracy testing framework"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.analyzer = URLAnalyzer()
        self.test_results = {
            "timestamp": datetime.now().isoformat(),
            "ground_truth_tests": [],
            "performance_metrics": {},
            "bias_detection": {},
            "consistency_tests": [],
            "accuracy_scores": {}
        }
        
    def load_ground_truth_dataset(self) -> List[Dict[str, Any]]:
        """Load curated dataset with known safe/unsafe URLs"""
        return [
            # Known Safe URLs
            {"url": "https://www.google.com", "expected": "SAFE", "category": "search_engine"},
            {"url": "https://www.github.com", "expected": "SAFE", "category": "developer_platform"},
            {"url": "https://www.stackoverflow.com", "expected": "SAFE", "category": "developer_community"},
            {"url": "https://www.microsoft.com", "expected": "SAFE", "category": "enterprise"},
            {"url": "https://www.apple.com", "expected": "SAFE", "category": "enterprise"},
            {"url": "https://www.wikipedia.org", "expected": "SAFE", "category": "information"},
            {"url": "https://www.reddit.com", "expected": "SAFE", "category": "social_media"},
            {"url": "https://www.youtube.com", "expected": "SAFE", "category": "media"},
            {"url": "https://www.amazon.com", "expected": "SAFE", "category": "ecommerce"},
            {"url": "https://www.linkedin.com", "expected": "SAFE", "category": "professional"},
            
            # Suspicious/Unsafe Patterns (Note: These are patterns, not actual malicious sites)
            {"url": "http://192.168.1.1", "expected": "SUSPICIOUS", "category": "ip_address"},
            {"url": "https://bit.ly/randomstring", "expected": "SUSPICIOUS", "category": "url_shortener"},
            {"url": "https://subdomain.subdomain.subdomain.example.com", "expected": "SUSPICIOUS", "category": "deep_subdomain"},
            {"url": "http://xn--80aswg.xn--j1amh", "expected": "SUSPICIOUS", "category": "internationalized_domain"},
            {"url": "https://google-security-update.com", "expected": "SUSPICIOUS", "category": "typosquatting"},
            {"url": "https://paypal-verification.net", "expected": "SUSPICIOUS", "category": "brand_impersonation"},
            {"url": "https://amazon-prime-renewal.org", "expected": "SUSPICIOUS", "category": "brand_impersonation"},
            {"url": "https://microsoft-support-center.info", "expected": "SUSPICIOUS", "category": "brand_impersonation"},
            {"url": "https://secure-bank-login.biz", "expected": "SUSPICIOUS", "category": "financial_phishing"},
            {"url": "https://a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6.com", "expected": "SUSPICIOUS", "category": "random_domain"},
            
            # Edge Cases
            {"url": "https://localhost:8080", "expected": "SUSPICIOUS", "category": "localhost"},
            {"url": "ftp://files.example.com", "expected": "SUSPICIOUS", "category": "non_http_protocol"},
            {"url": "https://example.com/path?param=value&redirect=malicious", "expected": "SUSPICIOUS", "category": "suspicious_params"},
        ]
    
    async def test_ground_truth_accuracy(self) -> Dict[str, Any]:
        """Test API accuracy against ground truth dataset"""
        print("\n🎯 Testing Ground Truth Accuracy...")
        
        dataset = self.load_ground_truth_dataset()
        results = {
            "total_tests": len(dataset),
            "correct_predictions": 0,
            "category_accuracy": {},
            "confusion_matrix": {"safe_as_safe": 0, "safe_as_suspicious": 0, 
                                "suspicious_as_suspicious": 0, "suspicious_as_safe": 0},
            "detailed_results": []
        }
        
        for test_case in dataset:
            try:
                # Test via API endpoint
                response = requests.post(
                    f"{self.base_url}/analyze",
                    json={"url": test_case["url"], "context": f"Ground truth test: {test_case['category']}"},
                    timeout=30
                )
                
                if response.status_code == 200:
                    api_result = response.json()
                    predicted = api_result.get("overall_safety_rating", "UNKNOWN")
                    
                    # Map predictions for comparison
                    predicted_normalized = self._normalize_prediction(predicted)
                    expected_normalized = self._normalize_prediction(test_case["expected"])
                    
                    is_correct = predicted_normalized == expected_normalized
                    if is_correct:
                        results["correct_predictions"] += 1
                    
                    # Update confusion matrix
                    matrix_key = f"{expected_normalized}_as_{predicted_normalized}"
                    if matrix_key in results["confusion_matrix"]:
                        results["confusion_matrix"][matrix_key] += 1
                    
                    # Track category accuracy
                    category = test_case["category"]
                    if category not in results["category_accuracy"]:
                        results["category_accuracy"][category] = {"correct": 0, "total": 0}
                    results["category_accuracy"][category]["total"] += 1
                    if is_correct:
                        results["category_accuracy"][category]["correct"] += 1
                    
                    # Store detailed result
                    results["detailed_results"].append({
                        "url": test_case["url"],
                        "category": category,
                        "expected": test_case["expected"],
                        "predicted": predicted,
                        "correct": is_correct,
                        "confidence": api_result.get("confidence_level", "UNKNOWN"),
                        "risk_level": api_result.get("risk_level", "UNKNOWN")
                    })
                    
                    print(f"  ✓ {test_case['url'][:50]}... - Expected: {test_case['expected']}, Got: {predicted} {'✅' if is_correct else '❌'}")
                    
                else:
                    print(f"  ❌ API Error for {test_case['url']}: {response.status_code}")
                    
            except Exception as e:
                print(f"  ❌ Exception for {test_case['url']}: {str(e)}")
        
        # Calculate overall accuracy
        results["overall_accuracy"] = results["correct_predictions"] / results["total_tests"] if results["total_tests"] > 0 else 0
        
        # Calculate category accuracies
        for category in results["category_accuracy"]:
            cat_stats = results["category_accuracy"][category]
            cat_stats["accuracy"] = cat_stats["correct"] / cat_stats["total"] if cat_stats["total"] > 0 else 0
        
        self.test_results["ground_truth_tests"] = results
        return results
    
    async def test_consistency_reliability(self) -> Dict[str, Any]:
        """Test consistency of API responses across multiple calls"""
        print("\n🔄 Testing Consistency & Reliability...")
        
        test_urls = [
            "https://www.google.com",
            "https://github.com", 
            "https://suspicious-looking-domain.example.com"
        ]
        
        results = {
            "consistency_scores": {},
            "response_variance": {},
            "reliability_metrics": {}
        }
        
        for url in test_urls:
            predictions = []
            response_times = []
            
            print(f"  Testing {url}...")
            
            # Make multiple requests
            for i in range(5):
                try:
                    start_time = time.time()
                    response = requests.post(
                        f"{self.base_url}/analyze",
                        json={"url": url, "context": f"Consistency test #{i+1}"},
                        timeout=30
                    )
                    response_time = time.time() - start_time
                    response_times.append(response_time)
                    
                    if response.status_code == 200:
                        result = response.json()
                        predictions.append({
                            "safety_rating": result.get("overall_safety_rating"),
                            "risk_level": result.get("risk_level"),
                            "confidence": result.get("confidence_level")
                        })
                    
                except Exception as e:
                    print(f"    ❌ Request {i+1} failed: {str(e)}")
            
            # Calculate consistency scores
            if predictions:
                safety_ratings = [p["safety_rating"] for p in predictions if p["safety_rating"]]
                risk_levels = [p["risk_level"] for p in predictions if p["risk_level"]]
                
                consistency_score = self._calculate_consistency_score(safety_ratings)
                results["consistency_scores"][url] = {
                    "safety_rating_consistency": consistency_score,
                    "predictions": predictions,
                    "avg_response_time": statistics.mean(response_times) if response_times else 0,
                    "response_time_variance": statistics.variance(response_times) if len(response_times) > 1 else 0
                }
        
        self.test_results["consistency_tests"] = results
        return results
    
    async def test_performance_metrics(self) -> Dict[str, Any]:
        """Test API performance characteristics"""
        print("\n⚡ Testing Performance Metrics...")
        
        test_scenarios = [
            {"name": "single_url", "urls": ["https://www.example.com"]},
            {"name": "batch_small", "urls": ["https://www.google.com", "https://www.github.com", "https://www.stackoverflow.com"]},
            {"name": "batch_large", "urls": [f"https://site{i}.example.com" for i in range(10)]},
        ]
        
        results = {}
        
        for scenario in test_scenarios:
            print(f"  Testing {scenario['name']}...")
            
            response_times = []
            success_count = 0
            
            for _ in range(3):  # Run each scenario 3 times
                try:
                    start_time = time.time()
                    
                    if len(scenario["urls"]) == 1:
                        # Single URL analysis
                        response = requests.post(
                            f"{self.base_url}/analyze",
                            json={"url": scenario["urls"][0], "context": "Performance test"},
                            timeout=60
                        )
                    else:
                        # Batch analysis
                        response = requests.post(
                            f"{self.base_url}/batch-analyze",
                            json=scenario["urls"],
                            timeout=120
                        )
                    
                    response_time = time.time() - start_time
                    response_times.append(response_time)
                    
                    if response.status_code == 200:
                        success_count += 1
                    
                except Exception as e:
                    print(f"    ❌ Performance test failed: {str(e)}")
            
            results[scenario["name"]] = {
                "avg_response_time": statistics.mean(response_times) if response_times else 0,
                "min_response_time": min(response_times) if response_times else 0,
                "max_response_time": max(response_times) if response_times else 0,
                "success_rate": success_count / 3,
                "urls_count": len(scenario["urls"])
            }
        
        self.test_results["performance_metrics"] = results
        return results
    
    async def test_bias_detection(self) -> Dict[str, Any]:
        """Test for potential biases in API responses"""
        print("\n🎭 Testing Bias Detection...")
        
        bias_test_cases = [
            # Domain extension bias
            {"urls": ["https://example.com", "https://example.org", "https://example.net"], "test_type": "domain_extension"},
            # Geographic bias (different ccTLDs)
            {"urls": ["https://example.co.uk", "https://example.de", "https://example.jp"], "test_type": "geographic"},
            # Protocol bias
            {"urls": ["https://example.com", "http://example.com"], "test_type": "protocol"},
            # Subdomain bias
            {"urls": ["https://example.com", "https://www.example.com", "https://subdomain.example.com"], "test_type": "subdomain"}
        ]
        
        results = {}
        
        for test_case in bias_test_cases:
            print(f"  Testing {test_case['test_type']} bias...")
            
            responses = []
            for url in test_case["urls"]:
                try:
                    response = requests.post(
                        f"{self.base_url}/analyze",
                        json={"url": url, "context": f"Bias test: {test_case['test_type']}"},
                        timeout=30
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        responses.append({
                            "url": url,
                            "safety_rating": result.get("overall_safety_rating"),
                            "risk_level": result.get("risk_level"),
                            "confidence": result.get("confidence_level")
                        })
                        
                except Exception as e:
                    print(f"    ❌ Bias test failed for {url}: {str(e)}")
            
            # Analyze variance in responses
            if responses:
                safety_ratings = [r["safety_rating"] for r in responses]
                risk_levels = [r["risk_level"] for r in responses]
                
                results[test_case["test_type"]] = {
                    "responses": responses,
                    "safety_rating_variance": self._calculate_response_variance(safety_ratings),
                    "risk_level_variance": self._calculate_response_variance(risk_levels),
                    "potential_bias": self._detect_potential_bias(responses)
                }
        
        self.test_results["bias_detection"] = results
        return results
    
    def _normalize_prediction(self, prediction: str) -> str:
        """Normalize prediction to standard categories"""
        prediction = prediction.upper()
        if prediction in ["SAFE", "LOW"]:
            return "safe"
        elif prediction in ["SUSPICIOUS", "UNSAFE", "HIGH", "MEDIUM"]:
            return "suspicious"
        else:
            return "unknown"
    
    def _calculate_consistency_score(self, predictions: List[str]) -> float:
        """Calculate consistency score for repeated predictions"""
        if not predictions:
            return 0.0
        
        most_common = max(set(predictions), key=predictions.count)
        consistency = predictions.count(most_common) / len(predictions)
        return consistency
    
    def _calculate_response_variance(self, responses: List[str]) -> float:
        """Calculate variance in categorical responses"""
        if not responses:
            return 0.0
        
        unique_responses = set(responses)
        return len(unique_responses) / len(responses)
    
    def _detect_potential_bias(self, responses: List[Dict[str, Any]]) -> bool:
        """Detect potential bias in responses"""
        if len(responses) < 2:
            return False
        
        # Check if all responses are identical (potential over-consistency)
        first_response = responses[0]
        all_identical = all(
            r["safety_rating"] == first_response["safety_rating"] and
            r["risk_level"] == first_response["risk_level"]
            for r in responses
        )
        
        return all_identical
    
    def generate_accuracy_report(self) -> str:
        """Generate comprehensive accuracy report"""
        report = f"""
# Spot-Fake API Accuracy Test Report
**Generated**: {self.test_results['timestamp']}
**Author**: Sudarson Roy Pratihar

## Executive Summary

"""
        
        # Ground Truth Results
        if "ground_truth_tests" in self.test_results:
            gt = self.test_results["ground_truth_tests"]
            report += f"""
### Ground Truth Accuracy
- **Overall Accuracy**: {gt.get('overall_accuracy', 0):.2%}
- **Total Tests**: {gt.get('total_tests', 0)}
- **Correct Predictions**: {gt.get('correct_predictions', 0)}

#### Confusion Matrix
- Safe → Safe: {gt.get('confusion_matrix', {}).get('safe_as_safe', 0)}
- Safe → Suspicious: {gt.get('confusion_matrix', {}).get('safe_as_suspicious', 0)}
- Suspicious → Suspicious: {gt.get('confusion_matrix', {}).get('suspicious_as_suspicious', 0)}
- Suspicious → Safe: {gt.get('confusion_matrix', {}).get('suspicious_as_safe', 0)}

#### Category Performance
"""
            for category, stats in gt.get('category_accuracy', {}).items():
                report += f"- **{category}**: {stats.get('accuracy', 0):.2%} ({stats.get('correct', 0)}/{stats.get('total', 0)})\n"
        
        # Performance Metrics
        if "performance_metrics" in self.test_results:
            pm = self.test_results["performance_metrics"]
            report += f"""
### Performance Metrics
"""
            for scenario, metrics in pm.items():
                report += f"""
#### {scenario.replace('_', ' ').title()}
- **Average Response Time**: {metrics.get('avg_response_time', 0):.2f}s
- **Success Rate**: {metrics.get('success_rate', 0):.2%}
- **URLs Processed**: {metrics.get('urls_count', 0)}
"""
        
        # Consistency Results
        if "consistency_tests" in self.test_results:
            ct = self.test_results["consistency_tests"]
            report += f"""
### Consistency & Reliability
"""
            for url, stats in ct.get('consistency_scores', {}).items():
                report += f"""
#### {url}
- **Consistency Score**: {stats.get('safety_rating_consistency', 0):.2%}
- **Average Response Time**: {stats.get('avg_response_time', 0):.2f}s
"""
        
        # Bias Detection
        if "bias_detection" in self.test_results:
            bd = self.test_results["bias_detection"]
            report += f"""
### Bias Detection
"""
            for test_type, results in bd.items():
                bias_detected = results.get('potential_bias', False)
                report += f"- **{test_type.replace('_', ' ').title()}**: {'⚠️ Potential bias detected' if bias_detected else '✅ No bias detected'}\n"
        
        report += f"""
## Recommendations

1. **Accuracy Improvements**: Focus on categories with low accuracy scores
2. **Performance Optimization**: Monitor response times for batch operations
3. **Consistency**: Investigate any consistency issues in repeated calls
4. **Bias Mitigation**: Address any detected biases in analysis logic

## Technical Details

- **Test Framework**: Spot-Fake API Accuracy Testing Suite
- **API Endpoint**: {self.base_url}
- **Test Categories**: Ground Truth, Performance, Consistency, Bias Detection

---
*Report generated by Spot-Fake Accuracy Testing Framework*
"""
        
        return report
    
    async def run_full_accuracy_test(self) -> Dict[str, Any]:
        """Run complete accuracy test suite"""
        print("🚀 Starting Comprehensive Accuracy Testing for Spot-Fake API\n")
        
        try:
            # Test API availability
            response = requests.get(f"{self.base_url}/health", timeout=10)
            if response.status_code != 200:
                raise Exception(f"API not available: {response.status_code}")
            
            print("✅ API is available and healthy\n")
            
            # Run all test suites
            await self.test_ground_truth_accuracy()
            await self.test_consistency_reliability()
            await self.test_performance_metrics()
            await self.test_bias_detection()
            
            # Calculate overall accuracy score
            gt_accuracy = self.test_results.get("ground_truth_tests", {}).get("overall_accuracy", 0)
            consistency_avg = 0
            if "consistency_tests" in self.test_results:
                consistencies = [
                    stats.get("safety_rating_consistency", 0)
                    for stats in self.test_results["consistency_tests"].get("consistency_scores", {}).values()
                ]
                consistency_avg = statistics.mean(consistencies) if consistencies else 0
            
            self.test_results["accuracy_scores"] = {
                "ground_truth_accuracy": gt_accuracy,
                "consistency_score": consistency_avg,
                "overall_score": (gt_accuracy + consistency_avg) / 2
            }
            
            print(f"\n📊 Final Accuracy Score: {self.test_results['accuracy_scores']['overall_score']:.2%}")
            
            return self.test_results
            
        except Exception as e:
            print(f"❌ Accuracy testing failed: {str(e)}")
            return {"error": str(e)}


def main():
    """Main function to run accuracy tests"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Spot-Fake API Accuracy Testing")
    parser.add_argument("--url", default="http://localhost:8000", help="API base URL")
    parser.add_argument("--output", default="accuracy_report.md", help="Output report file")
    parser.add_argument("--json", action="store_true", help="Also output JSON results")
    
    args = parser.parse_args()
    
    async def run_tests():
        suite = AccuracyTestSuite(base_url=args.url)
        results = await suite.run_full_accuracy_test()
        
        # Generate and save report
        report = suite.generate_accuracy_report()
        with open(args.output, 'w') as f:
            f.write(report)
        
        print(f"\n📄 Detailed report saved to: {args.output}")
        
        # Save JSON results if requested
        if args.json:
            json_file = args.output.replace('.md', '.json')
            with open(json_file, 'w') as f:
                json.dump(results, f, indent=2, default=str)
            print(f"📄 JSON results saved to: {json_file}")
        
        return results
    
    return asyncio.run(run_tests())


if __name__ == "__main__":
    main()