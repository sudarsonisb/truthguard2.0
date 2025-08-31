#!/usr/bin/env python3
"""
Simple API Benchmarking Script
Author: Sudarson Roy Pratihar

Quick benchmarking tool to test API accuracy with known datasets.
"""

import requests
import time
import json
from typing import List, Dict, Any


class SimpleAPIBenchmark:
    """Simple API benchmarking tool"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        
    def test_known_safe_urls(self) -> Dict[str, Any]:
        """Test with known safe URLs"""
        safe_urls = [
            "https://www.google.com",
            "https://www.github.com", 
            "https://www.stackoverflow.com",
            "https://www.microsoft.com",
            "https://www.wikipedia.org"
        ]
        
        results = {"correct": 0, "total": len(safe_urls), "details": []}
        
        print("Testing Known Safe URLs:")
        for url in safe_urls:
            try:
                response = requests.post(
                    f"{self.base_url}/analyze",
                    json={"url": url, "context": "Known safe test"},
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    safety_rating = result.get("overall_safety_rating", "UNKNOWN")
                    risk_level = result.get("risk_level", "UNKNOWN") 
                    
                    # Consider SAFE or LOW risk as correct for safe URLs
                    is_correct = safety_rating in ["SAFE"] or risk_level in ["LOW"]
                    
                    if is_correct:
                        results["correct"] += 1
                        print(f"  ✅ {url} - {safety_rating} ({risk_level})")
                    else:
                        print(f"  ❌ {url} - {safety_rating} ({risk_level}) - Expected SAFE")
                    
                    results["details"].append({
                        "url": url,
                        "expected": "SAFE",
                        "predicted": safety_rating,
                        "risk_level": risk_level,
                        "correct": is_correct
                    })
                else:
                    print(f"  ❌ {url} - API Error: {response.status_code}")
                    
            except Exception as e:
                print(f"  ❌ {url} - Exception: {str(e)}")
        
        accuracy = results["correct"] / results["total"] * 100
        print(f"\nSafe URLs Accuracy: {accuracy:.1f}% ({results['correct']}/{results['total']})")
        return results
    
    def test_suspicious_patterns(self) -> Dict[str, Any]:
        """Test with suspicious URL patterns"""
        suspicious_urls = [
            "http://192.168.1.1",  # IP address
            "https://bit.ly/test123",  # URL shortener
            "https://google-security-alert.com",  # Typosquatting
            "https://paypal-verification.net",  # Brand impersonation
            "https://subdomain.subdomain.example.com",  # Deep subdomain
        ]
        
        results = {"correct": 0, "total": len(suspicious_urls), "details": []}
        
        print("\nTesting Suspicious URL Patterns:")
        for url in suspicious_urls:
            try:
                response = requests.post(
                    f"{self.base_url}/analyze",
                    json={"url": url, "context": "Suspicious pattern test"},
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    safety_rating = result.get("overall_safety_rating", "UNKNOWN")
                    risk_level = result.get("risk_level", "UNKNOWN")
                    
                    # Consider SUSPICIOUS, UNSAFE, MEDIUM, or HIGH as correct for suspicious URLs
                    is_correct = (safety_rating in ["SUSPICIOUS", "UNSAFE"] or 
                                 risk_level in ["MEDIUM", "HIGH"])
                    
                    if is_correct:
                        results["correct"] += 1
                        print(f"  ✅ {url} - {safety_rating} ({risk_level})")
                    else:
                        print(f"  ❌ {url} - {safety_rating} ({risk_level}) - Expected SUSPICIOUS")
                    
                    results["details"].append({
                        "url": url,
                        "expected": "SUSPICIOUS",
                        "predicted": safety_rating,
                        "risk_level": risk_level,
                        "correct": is_correct
                    })
                else:
                    print(f"  ❌ {url} - API Error: {response.status_code}")
                    
            except Exception as e:
                print(f"  ❌ {url} - Exception: {str(e)}")
        
        accuracy = results["correct"] / results["total"] * 100
        print(f"\nSuspicious URLs Accuracy: {accuracy:.1f}% ({results['correct']}/{results['total']})")
        return results
    
    def test_api_performance(self) -> Dict[str, Any]:
        """Test API performance metrics"""
        test_url = "https://www.example.com"
        num_requests = 5
        
        print(f"\nTesting API Performance ({num_requests} requests):")
        
        response_times = []
        successful_requests = 0
        
        for i in range(num_requests):
            try:
                start_time = time.time()
                response = requests.post(
                    f"{self.base_url}/analyze",
                    json={"url": test_url, "context": f"Performance test {i+1}"},
                    timeout=30
                )
                end_time = time.time()
                
                response_time = end_time - start_time
                response_times.append(response_time)
                
                if response.status_code == 200:
                    successful_requests += 1
                    print(f"  Request {i+1}: {response_time:.2f}s ✅")
                else:
                    print(f"  Request {i+1}: {response_time:.2f}s ❌ (Status: {response.status_code})")
                    
            except Exception as e:
                print(f"  Request {i+1}: Failed - {str(e)}")
        
        if response_times:
            avg_time = sum(response_times) / len(response_times)
            min_time = min(response_times)
            max_time = max(response_times)
            success_rate = successful_requests / num_requests * 100
            
            print(f"\nPerformance Summary:")
            print(f"  Average Response Time: {avg_time:.2f}s")
            print(f"  Min Response Time: {min_time:.2f}s")
            print(f"  Max Response Time: {max_time:.2f}s")
            print(f"  Success Rate: {success_rate:.1f}%")
            
            return {
                "average_time": avg_time,
                "min_time": min_time,
                "max_time": max_time,
                "success_rate": success_rate,
                "total_requests": num_requests,
                "successful_requests": successful_requests
            }
        else:
            print("  No successful requests to measure performance")
            return {"error": "No successful requests"}
    
    def run_quick_benchmark(self) -> Dict[str, Any]:
        """Run quick benchmark test"""
        print("🚀 Starting Quick API Benchmark\n")
        
        # Check API health
        try:
            health_response = requests.get(f"{self.base_url}/health", timeout=10)
            if health_response.status_code == 200:
                health_data = health_response.json()
                print(f"✅ API Health: {health_data.get('status', 'unknown')}")
                if 'gemini_configured' in health_data:
                    gemini_status = "✅ Configured" if health_data['gemini_configured'] else "❌ Not Configured"
                    print(f"🤖 Gemini AI: {gemini_status}")
                print()
            else:
                print(f"❌ API Health Check Failed: {health_response.status_code}")
                return {"error": "API not healthy"}
        except Exception as e:
            print(f"❌ Cannot reach API: {str(e)}")
            return {"error": f"Cannot reach API: {str(e)}"}
        
        # Run tests
        safe_results = self.test_known_safe_urls()
        suspicious_results = self.test_suspicious_patterns()
        performance_results = self.test_api_performance()
        
        # Calculate overall accuracy
        total_correct = safe_results["correct"] + suspicious_results["correct"]
        total_tests = safe_results["total"] + suspicious_results["total"]
        overall_accuracy = total_correct / total_tests * 100 if total_tests > 0 else 0
        
        print(f"\n📊 Overall Results:")
        print(f"  Total Accuracy: {overall_accuracy:.1f}% ({total_correct}/{total_tests})")
        print(f"  Safe URLs: {safe_results['correct']}/{safe_results['total']} correct")
        print(f"  Suspicious URLs: {suspicious_results['correct']}/{suspicious_results['total']} correct")
        
        if 'average_time' in performance_results:
            print(f"  Avg Response Time: {performance_results['average_time']:.2f}s")
        
        return {
            "overall_accuracy": overall_accuracy,
            "safe_urls": safe_results,
            "suspicious_urls": suspicious_results,
            "performance": performance_results,
            "summary": {
                "total_correct": total_correct,
                "total_tests": total_tests,
                "accuracy_percentage": overall_accuracy
            }
        }


def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Simple API Benchmark")
    parser.add_argument("--url", default="http://localhost:8000", help="API base URL")
    parser.add_argument("--output", help="Save results to JSON file")
    
    args = parser.parse_args()
    
    benchmark = SimpleAPIBenchmark(base_url=args.url)
    results = benchmark.run_quick_benchmark()
    
    if args.output and "error" not in results:
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n📄 Results saved to: {args.output}")
    
    return results


if __name__ == "__main__":
    main()