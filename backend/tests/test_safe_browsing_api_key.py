#!/usr/bin/env python3
"""
Safe Browsing API Key Verification Test
Author: Sudarson Roy Pratihar

Quick test to verify if Google Safe Browsing API key is working correctly.
Integrated with the project's test suite structure.
"""

import sys
import asyncio
import pytest
from pathlib import Path

# Add the src directory to Python path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


class SafeBrowsingAPIVerifier:
    """Safe Browsing API key verification test class"""
    
    def __init__(self):
        self.test_results = {}
    
    async def verify_configuration(self) -> bool:
        """Verify Safe Browsing API configuration"""
        try:
            from spot_fake_backend.utils.safe_browsing import SafeBrowsingConfig, SafeBrowsingClient
            
            # Check configuration
            config = SafeBrowsingConfig()
            
            # Store configuration details
            self.test_results['configuration'] = {
                'api_key_present': bool(config.api_key),
                'api_key_length': len(config.api_key) if config.api_key else 0,
                'api_key_format_valid': config.api_key.startswith('AIzaSy') if config.api_key else False,
                'base_url': config.base_url,
                'is_configured': config.is_configured()
            }
            
            return config.is_configured()
            
        except ImportError as e:
            self.test_results['configuration'] = {'error': f'Import error: {str(e)}'}
            return False
        except Exception as e:
            self.test_results['configuration'] = {'error': f'Configuration error: {str(e)}'}
            return False
    
    async def verify_api_connectivity(self) -> bool:
        """Test API connectivity with a known safe URL"""
        try:
            from spot_fake_backend.utils.safe_browsing import SafeBrowsingClient, SafeBrowsingConfig
            
            config = SafeBrowsingConfig()
            client = SafeBrowsingClient(config)
            
            test_url = 'https://www.google.com'
            result = await client.check_url_safety(test_url)
            
            self.test_results['connectivity'] = {
                'test_url': test_url,
                'api_error': result.get('error'),
                'response_time': result.get('response_time', 0),
                'url_safe': result.get('safe', False),
                'api_configured': result.get('api_configured', False),
                'cache_hit': result.get('cache_hit', False)
            }
            
            return not result.get('error') and result.get('api_configured', False)
            
        except Exception as e:
            self.test_results['connectivity'] = {'error': f'Connectivity test failed: {str(e)}'}
            return False
    
    async def verify_threat_detection(self) -> bool:
        """Test threat detection with Google's official malware test URL"""
        try:
            from spot_fake_backend.utils.safe_browsing import SafeBrowsingClient, SafeBrowsingConfig
            
            config = SafeBrowsingConfig()
            client = SafeBrowsingClient(config)
            
            malware_url = 'http://malware.testing.google.test/testing/malware/'
            result = await client.check_url_safety(malware_url)
            
            threats_detected = not result.get('safe', True)
            threat_types = result.get('threat_types', [])
            
            self.test_results['threat_detection'] = {
                'test_url': malware_url,
                'threats_detected': threats_detected,
                'threat_types': threat_types,
                'response_time': result.get('response_time', 0),
                'api_error': result.get('error')
            }
            
            return threats_detected and 'MALWARE' in threat_types
            
        except Exception as e:
            self.test_results['threat_detection'] = {'error': f'Threat detection test failed: {str(e)}'}
            return False
    
    def print_detailed_results(self):
        """Print detailed verification results"""
        print('🔐 Google Safe Browsing API Key Verification')
        print('=' * 60)
        
        # Configuration results
        config_results = self.test_results.get('configuration', {})
        if 'error' in config_results:
            print(f'❌ Configuration Error: {config_results["error"]}')
        else:
            print('📋 Configuration Status:')
            print(f'   API Key Present: {config_results.get("api_key_present", False)}')
            print(f'   API Key Length: {config_results.get("api_key_length", 0)} characters')
            
            if config_results.get("api_key_present"):
                if config_results.get("api_key_format_valid"):
                    print('   API Key Format: ✅ Valid Google API key format')
                else:
                    print('   API Key Format: ❌ Invalid format (should start with AIzaSy)')
            else:
                print('   API Key Status: ❌ Not set')
                
            print(f'   Base URL: {config_results.get("base_url", "N/A")}')
            print(f'   Is Configured: {config_results.get("is_configured", False)}')
        
        print()
        
        # Connectivity results
        connectivity_results = self.test_results.get('connectivity', {})
        if 'error' in connectivity_results:
            print(f'❌ Connectivity Error: {connectivity_results["error"]}')
        else:
            print('🧪 API Connectivity Test:')
            print(f'   Test URL: {connectivity_results.get("test_url", "N/A")}')
            
            if connectivity_results.get("api_error"):
                print(f'   ❌ API Error: {connectivity_results["api_error"]}')
            else:
                print('   ✅ API Call Successful!')
                print(f'   Response Time: {connectivity_results.get("response_time", 0):.3f}s')
                print(f'   URL Safe: {connectivity_results.get("url_safe", "Unknown")}')
                print(f'   API Configured: {connectivity_results.get("api_configured", False)}')
                print(f'   Cache Hit: {connectivity_results.get("cache_hit", False)}')
        
        print()
        
        # Threat detection results
        threat_results = self.test_results.get('threat_detection', {})
        if 'error' in threat_results:
            print(f'❌ Threat Detection Error: {threat_results["error"]}')
        else:
            print('🦠 Threat Detection Test:')
            print(f'   Test URL: {threat_results.get("test_url", "N/A")}')
            
            if threat_results.get("api_error"):
                print(f'   ❌ API Error: {threat_results["api_error"]}')
            else:
                print(f'   Threats Detected: {threat_results.get("threats_detected", False)}')
                print(f'   Threat Types: {threat_results.get("threat_types", [])}')
                print(f'   Response Time: {threat_results.get("response_time", 0):.3f}s')
    
    async def run_full_verification(self) -> bool:
        """Run complete API key verification"""
        print('🔐 Starting Safe Browsing API Key Verification...')
        
        # Test configuration
        config_success = await self.verify_configuration()
        if not config_success:
            self.print_detailed_results()
            return False
        
        # Test API connectivity
        connectivity_success = await self.verify_api_connectivity()
        if not connectivity_success:
            self.print_detailed_results()
            return False
        
        # Test threat detection
        threat_detection_success = await self.verify_threat_detection()
        
        # Print results
        self.print_detailed_results()
        
        # Print summary
        print()
        print('=' * 60)
        overall_success = config_success and connectivity_success and threat_detection_success
        
        if overall_success:
            print('🎉 Google Safe Browsing API Key: WORKING CORRECTLY!')
            print('   ✅ Configuration valid')
            print('   ✅ API connectivity confirmed')
            print('   ✅ Threat detection functional')
            print()
            print('💡 Your Safe Browsing integration is ready to use!')
        else:
            print('🚨 Google Safe Browsing API Key: NOT WORKING')
            print()
            print('🔧 Troubleshooting Steps:')
            print('   1. Check your .env file contains SAFE_BROWSING_API_KEY')
            print('   2. Verify API key format starts with "AIzaSy" and is ~39 characters')
            print('   3. Ensure Safe Browsing API is enabled in Google Cloud Console')
            print('   4. Check API key has Safe Browsing API permissions')
            print('   5. Verify your Google Cloud project has billing enabled')
            print('   6. Check API quotas are not exceeded')
            print()
            print('📚 For setup instructions, see: docs/SAFE_BROWSING_SETUP.md')
        
        return overall_success


# Pytest integration
class TestSafeBrowsingAPI:
    """Test class for pytest integration"""
    
    @pytest.mark.asyncio
    async def test_safe_browsing_configuration(self):
        """Test Safe Browsing API configuration"""
        verifier = SafeBrowsingAPIVerifier()
        success = await verifier.verify_configuration()
        assert success, f"Safe Browsing API configuration failed: {verifier.test_results.get('configuration', {})}"
    
    @pytest.mark.asyncio
    async def test_safe_browsing_connectivity(self):
        """Test Safe Browsing API connectivity"""
        verifier = SafeBrowsingAPIVerifier()
        
        # First verify configuration
        config_success = await verifier.verify_configuration()
        if not config_success:
            pytest.skip("Safe Browsing API not properly configured")
        
        success = await verifier.verify_connectivity()
        assert success, f"Safe Browsing API connectivity failed: {verifier.test_results.get('connectivity', {})}"
    
    @pytest.mark.asyncio
    async def test_safe_browsing_threat_detection(self):
        """Test Safe Browsing API threat detection"""
        verifier = SafeBrowsingAPIVerifier()
        
        # First verify configuration
        config_success = await verifier.verify_configuration()
        if not config_success:
            pytest.skip("Safe Browsing API not properly configured")
        
        success = await verifier.verify_threat_detection()
        assert success, f"Safe Browsing API threat detection failed: {verifier.test_results.get('threat_detection', {})}"
    
    @pytest.mark.asyncio
    async def test_safe_browsing_full_verification(self):
        """Test complete Safe Browsing API verification"""
        verifier = SafeBrowsingAPIVerifier()
        success = await verifier.run_full_verification()
        assert success, "Complete Safe Browsing API verification failed"


async def main():
    """Main function for standalone execution"""
    verifier = SafeBrowsingAPIVerifier()
    success = await verifier.run_full_verification()
    return 0 if success else 1


if __name__ == "__main__":
    # Run as standalone script
    exit_code = asyncio.run(main())
    sys.exit(exit_code)