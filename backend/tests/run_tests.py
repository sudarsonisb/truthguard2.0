#!/usr/bin/env python3
"""
Test Runner for Spot-Fake API Accuracy Testing
Author: Sudarson Roy Pratihar

Simple script to run different types of accuracy tests.
"""

import sys
import os
import argparse
import subprocess

def run_basic_api_test():
    """Run basic API functionality test"""
    print("🔧 Running Basic API Test...")
    try:
        result = subprocess.run([
            sys.executable, "tests/test_api.py"
        ], capture_output=True, text=True, cwd=os.path.dirname(__file__))
        
        if result.returncode == 0:
            print("✅ Basic API test passed")
            print(result.stdout)
            return True
        else:
            print("❌ Basic API test failed")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Error running basic test: {e}")
        return False

def run_quick_benchmark():
    """Run quick benchmark test"""
    print("\n🚀 Running Quick Benchmark...")
    try:
        result = subprocess.run([
            sys.executable, "tests/benchmark_api.py"
        ], cwd=os.path.dirname(__file__))
        
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running benchmark: {e}")
        return False

def run_comprehensive_test():
    """Run comprehensive accuracy test"""
    print("\n🎯 Running Comprehensive Accuracy Test...")
    try:
        result = subprocess.run([
            sys.executable, "tests/test_accuracy.py", 
            "--output", "accuracy_report.md",
            "--json"
        ], cwd=os.path.dirname(__file__))
        
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error running comprehensive test: {e}")
        return False

def check_api_health(base_url="http://localhost:8000"):
    """Check if API is healthy before running tests"""
    print(f"🏥 Checking API health at {base_url}...")
    try:
        import requests
        response = requests.get(f"{base_url}/health", timeout=10)
        if response.status_code == 200:
            health_data = response.json()
            print(f"✅ API is healthy: {health_data.get('status', 'unknown')}")
            
            # Check Gemini configuration
            api_status = requests.get(f"{base_url}/api-status", timeout=10)
            if api_status.status_code == 200:
                status_data = api_status.json()
                gemini_configured = status_data.get("gemini_ai", {}).get("configured", False)
                if gemini_configured:
                    print("✅ Gemini AI is configured")
                else:
                    print("⚠️ Gemini AI is not configured - tests may have limited functionality")
            
            return True
        else:
            print(f"❌ API health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot reach API: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Spot-Fake API Test Runner")
    parser.add_argument("--test", choices=["basic", "benchmark", "comprehensive", "all"], 
                       default="benchmark", help="Type of test to run")
    parser.add_argument("--url", default="http://localhost:8000", help="API base URL")
    parser.add_argument("--skip-health", action="store_true", help="Skip health check")
    
    args = parser.parse_args()
    
    print("🧪 Spot-Fake API Test Runner")
    print("=" * 40)
    
    # Change to backend directory
    backend_dir = os.path.join(os.path.dirname(__file__), "..")
    os.chdir(backend_dir)
    
    # Check API health unless skipped
    if not args.skip_health:
        if not check_api_health(args.url):
            print("\n❌ API is not healthy. Please start the API server first:")
            print("   python scripts/start_server.py")
            return 1
    
    success = True
    
    if args.test == "basic":
        success = run_basic_api_test()
    elif args.test == "benchmark":
        success = run_quick_benchmark()
    elif args.test == "comprehensive":
        success = run_comprehensive_test()
    elif args.test == "all":
        success = (run_basic_api_test() and 
                  run_quick_benchmark() and 
                  run_comprehensive_test())
    
    print("\n" + "=" * 40)
    if success:
        print("✅ All tests completed successfully!")
        return 0
    else:
        print("❌ Some tests failed. Check the output above for details.")
        return 1

if __name__ == "__main__":
    sys.exit(main())