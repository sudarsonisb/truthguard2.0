#!/usr/bin/env python3
"""
Unit Tests for URLAnalyzer Core Logic
Author: Sudarson Roy Pratihar

Unit tests for the core URL analysis functionality.
"""

import sys
import os
import asyncio
import unittest
from unittest.mock import patch, MagicMock

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from spot_fake_backend.core.analyzer import URLAnalyzer


class TestURLAnalyzer(unittest.TestCase):
    """Test cases for URLAnalyzer class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.analyzer = URLAnalyzer()
    
    def test_parse_url_structure_basic(self):
        """Test basic URL structure parsing"""
        url = "https://www.example.com/path?param=value"
        result = self.analyzer.parse_url_structure(url)
        
        self.assertEqual(result["protocol"], "https")
        self.assertEqual(result["full_domain"], "www.example.com")
        self.assertEqual(result["main_domain"], "example.com")
        self.assertEqual(result["subdomains"], ["www"])
        self.assertEqual(result["subdomain_count"], 1)
        self.assertEqual(result["path"], "/path")
        self.assertIn("param", result["query_params"])
        self.assertEqual(result["query_params"]["param"], "value")
    
    def test_parse_url_structure_complex(self):
        """Test complex URL structure parsing"""
        url = "https://sub1.sub2.example.org/deep/path?param1=val1&param2=val2&flag"
        result = self.analyzer.parse_url_structure(url)
        
        self.assertEqual(result["protocol"], "https")
        self.assertEqual(result["main_domain"], "example.org")
        self.assertEqual(result["subdomains"], ["sub1", "sub2"])
        self.assertEqual(result["subdomain_count"], 2)
        self.assertEqual(result["path"], "/deep/path")
        self.assertEqual(result["query_params"]["param1"], "val1")
        self.assertEqual(result["query_params"]["param2"], "val2")
        self.assertEqual(result["query_params"]["flag"], "")  # Parameter without value
    
    def test_parse_url_structure_no_protocol(self):
        """Test URL parsing without protocol"""
        url = "example.com/path"
        result = self.analyzer.parse_url_structure(url)
        
        self.assertEqual(result["protocol"], "https")  # Should default to https
        self.assertEqual(result["main_domain"], "example.com")
        self.assertEqual(result["subdomain_count"], 0)
    
    def test_check_suspicious_patterns_ip_address(self):
        """Test detection of IP address patterns"""
        ip_url = "http://192.168.1.1/path"
        patterns = self.analyzer.check_suspicious_patterns(ip_url)
        
        # Should detect IP address pattern
        self.assertTrue(any("192.168.1.1" in pattern or "[0-9]" in pattern for pattern in patterns))
    
    def test_check_suspicious_patterns_url_shortener(self):
        """Test detection of URL shortener patterns"""
        short_url = "https://bit.ly/abc123"
        patterns = self.analyzer.check_suspicious_patterns(short_url)
        
        # Should detect URL shortener pattern
        self.assertTrue(any("bit.ly" in pattern for pattern in patterns))
    
    def test_check_suspicious_patterns_clean_url(self):
        """Test that clean URLs don't trigger patterns"""
        clean_url = "https://www.example.com/normal-path"
        patterns = self.analyzer.check_suspicious_patterns(clean_url)
        
        # Should not detect any suspicious patterns
        self.assertEqual(len(patterns), 0)
    
    def test_check_suspicious_patterns_long_domain(self):
        """Test detection of suspiciously long domains"""
        long_domain_url = "https://verylongandomdomainname12345678901234567890.com"
        patterns = self.analyzer.check_suspicious_patterns(long_domain_url)
        
        # Should detect long domain pattern
        self.assertTrue(len(patterns) > 0)
    
    @patch('httpx.AsyncClient')
    async def test_url_accessibility_success(self, mock_client):
        """Test successful URL accessibility check"""
        # Mock successful HTTP response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.headers = {"content-type": "text/html"}
        mock_response.url = "https://www.example.com"
        
        mock_client_instance = MagicMock()
        mock_client_instance.head.return_value = mock_response
        mock_client.return_value.__aenter__.return_value = mock_client_instance
        
        result = await self.analyzer.test_url_accessibility("https://www.example.com")
        
        self.assertTrue(result["accessible"])
        self.assertEqual(result["status_code"], 200)
        self.assertEqual(result["final_url"], "https://www.example.com")
        self.assertFalse(result["redirected"])
    
    @patch('httpx.AsyncClient')
    async def test_url_accessibility_timeout(self, mock_client):
        """Test URL accessibility timeout handling"""
        # Mock timeout exception
        import httpx
        mock_client_instance = MagicMock()
        mock_client_instance.head.side_effect = httpx.TimeoutException("Request timeout")
        mock_client.return_value.__aenter__.return_value = mock_client_instance
        
        result = await self.analyzer.test_url_accessibility("https://slow-site.com")
        
        self.assertFalse(result["accessible"])
        self.assertEqual(result["error"], "Request timeout")
    
    @patch('httpx.AsyncClient')
    async def test_url_accessibility_connection_error(self, mock_client):
        """Test URL accessibility connection error handling"""
        # Mock connection error
        import httpx
        mock_client_instance = MagicMock()
        mock_client_instance.head.side_effect = httpx.ConnectError("Connection failed")
        mock_client.return_value.__aenter__.return_value = mock_client_instance
        
        result = await self.analyzer.test_url_accessibility("https://nonexistent-site.com")
        
        self.assertFalse(result["accessible"])
        self.assertEqual(result["error"], "Connection failed")
    
    def test_calculate_security_header_score(self):
        """Test security header score calculation"""
        # Test with all security headers present
        headers_full = {
            "strict-transport-security": "max-age=31536000",
            "content-security-policy": "default-src 'self'",
            "x-frame-options": "DENY",
            "x-content-type-options": "nosniff",
            "x-xss-protection": "1; mode=block"
        }
        score_full = self.analyzer._calculate_security_header_score(headers_full)
        self.assertEqual(score_full, 5)
        
        # Test with partial headers
        headers_partial = {
            "strict-transport-security": "max-age=31536000",
            "x-frame-options": "DENY"
        }
        score_partial = self.analyzer._calculate_security_header_score(headers_partial)
        self.assertEqual(score_partial, 2)
        
        # Test with no security headers
        headers_none = {"content-type": "text/html"}
        score_none = self.analyzer._calculate_security_header_score(headers_none)
        self.assertEqual(score_none, 0)
    
    def test_load_basic_threat_intelligence(self):
        """Test threat intelligence loading"""
        # Test that threat intelligence is initialized
        self.assertIsInstance(self.analyzer.threat_intelligence, dict)
        self.assertIn("malicious_ips", self.analyzer.threat_intelligence)
        self.assertIn("malicious_domains", self.analyzer.threat_intelligence)
        self.assertIn("suspicious_asns", self.analyzer.threat_intelligence)
    
    def test_gemini_config_initialization(self):
        """Test Gemini configuration initialization"""
        # Test that Gemini config is initialized
        self.assertIsNotNone(self.analyzer.gemini_config)
        # Should have a model name even if not configured
        self.assertIsNotNone(self.analyzer.gemini_config.model_name)


class TestURLAnalyzerAsync(unittest.IsolatedAsyncioTestCase):
    """Async test cases for URLAnalyzer"""
    
    async def asyncSetUp(self):
        """Set up async test fixtures"""
        self.analyzer = URLAnalyzer()
    
    async def test_enhanced_http_analysis_structure(self):
        """Test enhanced HTTP analysis result structure"""
        # Use a mock instead of making real HTTP requests
        with patch('httpx.AsyncClient') as mock_client:
            mock_response = MagicMock()
            mock_response.status_code = 200
            mock_response.url = "https://www.example.com"
            mock_response.headers = {"content-type": "text/html"}
            
            mock_client_instance = MagicMock()
            mock_client_instance.get.return_value = mock_response
            mock_client.return_value.__aenter__.return_value = mock_client_instance
            
            # Mock the event loop time
            with patch('asyncio.get_event_loop') as mock_loop:
                mock_loop.return_value.time.side_effect = [0.0, 1.5]  # 1.5 second response
                
                result = await self.analyzer.enhanced_http_analysis("https://www.example.com")
                
                # Verify result structure
                self.assertIn("accessibility", result)
                self.assertIn("security_headers", result)
                self.assertIn("response_timing", result)
                
                # Verify accessibility data
                self.assertTrue(result["accessibility"]["accessible"])
                self.assertEqual(result["accessibility"]["status_code"], 200)
                
                # Verify timing data
                self.assertEqual(result["response_timing"]["total_time_seconds"], 1.5)
                self.assertEqual(result["response_timing"]["performance_rating"], "FAST")


def run_unit_tests():
    """Run all unit tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestURLAnalyzer))
    suite.addTests(loader.loadTestsFromTestCase(TestURLAnalyzerAsync))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    print("🧪 Running URLAnalyzer Unit Tests")
    print("=" * 40)
    
    success = run_unit_tests()
    
    if success:
        print("\n✅ All unit tests passed!")
        sys.exit(0)
    else:
        print("\n❌ Some unit tests failed!")
        sys.exit(1)