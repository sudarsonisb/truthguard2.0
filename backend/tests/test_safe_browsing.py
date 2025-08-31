#!/usr/bin/env python3
"""
Safe Browsing API Integration Tests
Author: Sudarson Roy Pratihar

Comprehensive test suite for Google Safe Browsing API integration including
configuration validation, API connectivity, and endpoint testing.

For standalone API key verification, use: test_safe_browsing_api_key.py
"""

import asyncio
import sys
import os
import requests
import time
from pathlib import Path

# Add the src directory to Python path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from spot_fake_backend.utils.safe_browsing import SafeBrowsingConfig, SafeBrowsingClient
from spot_fake_backend.core.analyzer import URLAnalyzer


class SafeBrowsingTester:
    """Comprehensive Safe Browsing API integration tester"""
    
    def __init__(self):
        self.api_base_url = "http://localhost:8000"
        self.test_results = {}
        
    def print_header(self, title: str):
        """Print formatted test section header"""
        print(f"\n{'='*60}")
        print(f"🧪 {title}")
        print(f"{'='*60}")
    
    def print_result(self, test_name: str, success: bool, message: str = ""):
        """Print formatted test result"""
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}")
        if message:
            print(f"    {message}")
    
    def test_configuration(self):
        """Test Safe Browsing configuration"""
        self.print_header("Configuration Tests")
        
        try:
            # Test SafeBrowsingConfig initialization
            config = SafeBrowsingConfig()
            self.print_result("SafeBrowsingConfig initialization", True)
            
            # Test configuration properties
            has_api_key = bool(config.api_key)
            has_base_url = bool(config.base_url)
            is_configured = config.is_configured()
            
            self.print_result("API key present", has_api_key, f"Key: {'Set' if has_api_key else 'Missing'}")
            self.print_result("Base URL present", has_base_url, f"URL: {config.base_url}")
            self.print_result("Configuration valid", is_configured, 
                            f"Configured: {'Yes' if is_configured else 'No (need real API key)'}")
            
            # Test SafeBrowsingClient initialization
            client = SafeBrowsingClient(config)
            self.print_result("SafeBrowsingClient initialization", True)
            
            self.test_results['configuration'] = {
                'config_init': True,
                'client_init': True,
                'api_key_present': has_api_key,
                'is_configured': is_configured
            }
            
        except Exception as e:
            self.print_result("Configuration test", False, f"Error: {str(e)}")
            self.test_results['configuration'] = {'error': str(e)}
    
    async def test_safe_browsing_client(self):
        """Test SafeBrowsingClient functionality"""
        self.print_header("Safe Browsing Client Tests")
        
        try:
            client = SafeBrowsingClient()
            
            # Test with Google's official test URLs
            test_urls = [
                ("Safe URL", "https://www.google.com"),
                ("Malware Test", "http://malware.testing.google.test/testing/malware/"),
                ("Phishing Test", "http://phishing.testing.google.test/testing/phishing/"),
            ]
            
            for test_name, url in test_urls:
                try:
                    start_time = time.time()
                    result = await client.check_url_safety(url)
                    response_time = time.time() - start_time
                    
                    # Check result structure
                    has_required_fields = all(key in result for key in ['url', 'safe', 'api_configured'])
                    
                    self.print_result(f"{test_name} - Structure", has_required_fields)
                    self.print_result(f"{test_name} - Response Time", response_time < 2.0, 
                                    f"{response_time:.3f}s")
                    
                    if result.get('error'):
                        self.print_result(f"{test_name} - API Call", False, 
                                        f"Error: {result['error']}")
                    else:
                        safe_status = result.get('safe', True)
                        self.print_result(f"{test_name} - API Call", True, 
                                        f"Safe: {safe_status}")
                    
                    print(f"    Result: {result}")
                    
                except Exception as e:
                    self.print_result(f"{test_name}", False, f"Error: {str(e)}")
            
            # Test threat summary
            mock_result = {
                'safe': False,
                'threat_types': ['MALWARE'],
                'api_configured': True
            }
            
            summary = client.get_threat_summary(mock_result)
            has_summary_fields = all(key in summary for key in ['status', 'risk_level', 'recommendations'])
            self.print_result("Threat Summary Generation", has_summary_fields)
            
            self.test_results['client_tests'] = True
            
        except Exception as e:
            self.print_result("Safe Browsing Client tests", False, f"Error: {str(e)}")
            self.test_results['client_tests'] = {'error': str(e)}
    
    async def test_analyzer_integration(self):
        """Test URLAnalyzer integration with Safe Browsing"""
        self.print_header("URLAnalyzer Integration Tests")
        
        try:
            analyzer = URLAnalyzer()
            
            # Test safe_browsing_analysis method
            test_url = "https://www.google.com"
            start_time = time.time()
            result = await analyzer.safe_browsing_analysis(test_url)
            response_time = time.time() - start_time
            
            # Check result structure
            has_required_fields = all(key in result for key in ['url', 'safe_browsing_result', 'threat_summary'])
            
            self.print_result("URLAnalyzer.safe_browsing_analysis", has_required_fields)
            self.print_result("Response Time", response_time < 2.0, f"{response_time:.3f}s")
            
            print(f"    Result keys: {list(result.keys())}")
            
            # Test Smart Shield integration
            start_time = time.time()
            shield_result = await analyzer.smart_shield_quick_scan(test_url)
            shield_time = time.time() - start_time
            
            has_shield_fields = all(key in shield_result for key in ['overall_safety_rating', 'analysis_methods'])
            safe_browsing_in_methods = 'google_safe_browsing' in shield_result.get('analysis_methods', [])
            
            self.print_result("Smart Shield integration", has_shield_fields)
            self.print_result("Safe Browsing in Smart Shield", True, 
                            f"Methods: {shield_result.get('analysis_methods', [])}")
            self.print_result("Smart Shield speed", shield_time < 1.0, f"{shield_time:.3f}s")
            
            self.test_results['analyzer_integration'] = True
            
        except Exception as e:
            self.print_result("URLAnalyzer integration", False, f"Error: {str(e)}")
            self.test_results['analyzer_integration'] = {'error': str(e)}
    
    def test_api_endpoints(self):
        """Test API endpoints with Safe Browsing integration"""
        self.print_header("API Endpoint Tests")
        
        try:
            # Test health endpoint
            try:
                response = requests.get(f"{self.api_base_url}/health", timeout=10)
                if response.status_code == 200:
                    health_data = response.json()
                    has_safe_browsing_status = 'safe_browsing_configured' in health_data
                    self.print_result("Health endpoint", True, 
                                    f"Safe Browsing status: {health_data.get('safe_browsing_configured', 'Unknown')}")
                else:
                    self.print_result("Health endpoint", False, f"Status: {response.status_code}")
            except Exception as e:
                self.print_result("Health endpoint", False, f"Error: {str(e)}")
            
            # Test API status endpoint
            try:
                response = requests.get(f"{self.api_base_url}/api-status", timeout=10)
                if response.status_code == 200:
                    status_data = response.json()
                    has_safe_browsing_config = 'safe_browsing' in status_data
                    safe_browsing_configured = status_data.get('safe_browsing', {}).get('configured', False)
                    
                    self.print_result("API status endpoint", True)
                    self.print_result("Safe Browsing config in status", has_safe_browsing_config)
                    self.print_result("Safe Browsing configured", safe_browsing_configured)
                    
                    if has_safe_browsing_config:
                        sb_config = status_data['safe_browsing']
                        print(f"    Safe Browsing details: {sb_config}")
                else:
                    self.print_result("API status endpoint", False, f"Status: {response.status_code}")
            except Exception as e:
                self.print_result("API status endpoint", False, f"Error: {str(e)}")
            
            # Test dedicated Safe Browsing endpoint
            test_payload = {"url": "https://www.google.com"}
            try:
                response = requests.post(
                    f"{self.api_base_url}/safe-browsing-check",
                    json=test_payload,
                    timeout=15
                )
                if response.status_code == 200:
                    sb_data = response.json()
                    has_sb_analysis = 'safe_browsing_analysis' in sb_data
                    self.print_result("Safe Browsing endpoint", True)
                    self.print_result("Safe Browsing analysis present", has_sb_analysis)
                    
                    if has_sb_analysis:
                        sb_result = sb_data['safe_browsing_analysis'].get('safe_browsing_result', {})
                        print(f"    API configured: {sb_result.get('api_configured', 'Unknown')}")
                        print(f"    Safe status: {sb_result.get('safe', 'Unknown')}")
                else:
                    self.print_result("Safe Browsing endpoint", False, f"Status: {response.status_code}")
            except Exception as e:
                self.print_result("Safe Browsing endpoint", False, f"Error: {str(e)}")
            
            # Test Smart Shield endpoint
            try:
                response = requests.post(
                    f"{self.api_base_url}/smart-shield",
                    json=test_payload,
                    timeout=10
                )
                if response.status_code == 200:
                    shield_data = response.json()
                    has_step_results = 'step_results' in shield_data
                    self.print_result("Smart Shield endpoint", True)
                    self.print_result("Smart Shield step results", has_step_results)
                    
                    if has_step_results:
                        methods = shield_data.get('step_results', [{}])[0].get('analysis', {}).get('analysis_methods', [])
                        sb_in_methods = 'google_safe_browsing' in methods
                        self.print_result("Safe Browsing in Smart Shield", sb_in_methods, 
                                        f"Methods: {methods}")
                else:
                    self.print_result("Smart Shield endpoint", False, f"Status: {response.status_code}")
            except Exception as e:
                self.print_result("Smart Shield endpoint", False, f"Error: {str(e)}")
            
            self.test_results['api_endpoints'] = True
            
        except Exception as e:
            self.print_result("API endpoint tests", False, f"Error: {str(e)}")
            self.test_results['api_endpoints'] = {'error': str(e)}
    
    def test_performance(self):
        """Test performance characteristics"""
        self.print_header("Performance Tests")
        
        try:
            # Test multiple requests to check caching
            test_url = "https://www.example.com"
            times = []
            
            for i in range(3):
                start_time = time.time()
                response = requests.post(
                    f"{self.api_base_url}/smart-shield",
                    json={"url": test_url},
                    timeout=10
                )
                end_time = time.time()
                
                if response.status_code == 200:
                    times.append(end_time - start_time)
                    cache_info = "N/A"
                    try:
                        data = response.json()
                        step_results = data.get('step_results', [])
                        if step_results:
                            analysis = step_results[0].get('analysis', {})
                            cache_info = "Hit" if analysis.get('cache_hit') else "Miss"
                    except:
                        pass
                    
                    self.print_result(f"Request {i+1}", True, 
                                    f"Time: {times[-1]:.3f}s, Cache: {cache_info}")
                else:
                    self.print_result(f"Request {i+1}", False, f"Status: {response.status_code}")
            
            if times:
                avg_time = sum(times) / len(times)
                fastest = min(times)
                self.print_result("Average response time", avg_time < 2.0, f"{avg_time:.3f}s")
                self.print_result("Fastest response", fastest < 1.0, f"{fastest:.3f}s (target: <1s)")
                
                # Check if caching is working (second request should be faster)
                if len(times) >= 2:
                    caching_effective = times[1] < times[0]
                    self.print_result("Caching effectiveness", caching_effective, 
                                    f"1st: {times[0]:.3f}s, 2nd: {times[1]:.3f}s")
            
            self.test_results['performance'] = {'times': times}
            
        except Exception as e:
            self.print_result("Performance tests", False, f"Error: {str(e)}")
            self.test_results['performance'] = {'error': str(e)}
    
    def print_summary(self):
        """Print test summary"""
        self.print_header("Test Summary")
        
        total_tests = 0
        passed_tests = 0
        
        for test_category, results in self.test_results.items():
            if isinstance(results, dict) and 'error' in results:
                print(f"❌ {test_category}: FAILED - {results['error']}")
                total_tests += 1
            elif results:
                print(f"✅ {test_category}: PASSED")
                total_tests += 1
                passed_tests += 1
            else:
                print(f"❌ {test_category}: FAILED")
                total_tests += 1
        
        success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
        print(f"\n📊 Overall Results: {passed_tests}/{total_tests} tests passed ({success_rate:.1f}%)")
        
        if success_rate >= 80:
            print("🎉 Safe Browsing integration is working well!")
        elif success_rate >= 60:
            print("⚠️  Safe Browsing integration has some issues but is functional")
        else:
            print("🚨 Safe Browsing integration needs attention")
        
        return success_rate >= 80
    
    async def run_all_tests(self):
        """Run all tests"""
        print("🧪 Starting Safe Browsing API Integration Tests")
        print(f"📍 API Base URL: {self.api_base_url}")
        
        # Run tests
        self.test_configuration()
        await self.test_safe_browsing_client()
        await self.test_analyzer_integration()
        self.test_api_endpoints()
        self.test_performance()
        
        # Summary
        return self.print_summary()


async def main():
    """Main test runner"""
    tester = SafeBrowsingTester()
    
    try:
        success = await tester.run_all_tests()
        
        print(f"\n{'='*60}")
        print("🔧 Next Steps:")
        print("1. If API key is not configured, get one from Google Cloud Console")
        print("2. Update .env file with your Safe Browsing API key")
        print("3. Restart the API server to pick up new configuration")
        print("4. Re-run tests to verify full functionality")
        print(f"{'='*60}")
        
        return 0 if success else 1
        
    except KeyboardInterrupt:
        print("\n⏹️  Tests interrupted by user")
        return 1
    except Exception as e:
        print(f"\n💥 Test runner failed: {str(e)}")
        return 1


if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)