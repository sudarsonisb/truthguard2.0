#!/usr/bin/env python3
"""
Google Safe Browsing API Integration
Author: Sudarson Roy Pratihar

Safe Browsing API client for real-time URL threat detection.
Provides integration with Google's Safe Browsing service for malware,
phishing, and unwanted software detection.
"""

import os
import time
import asyncio
import httpx
from typing import Dict, List, Any, Optional
from pathlib import Path
from urllib.parse import urlparse


class SafeBrowsingConfig:
    """Configuration management for Google Safe Browsing API"""
    
    def __init__(self):
        # Load environment variables from config directory
        config_dir = Path(__file__).parent.parent.parent.parent / "config"
        env_file = config_dir / ".env"
        
        if env_file.exists():
            from dotenv import load_dotenv
            load_dotenv(dotenv_path=env_file)
        
        self.api_key = os.getenv('SAFE_BROWSING_API_KEY', 'your_safe_browsing_api_key_here')
        self.base_url = os.getenv('SAFE_BROWSING_BASE_URL', 'https://safebrowsing.googleapis.com/v4')
        self.client_id = "spot-fake-analyzer"
        self.client_version = "1.0.0"
        
    def is_configured(self) -> bool:
        """Check if Safe Browsing API is properly configured"""
        return bool(self.api_key and 
                   self.api_key != 'your_safe_browsing_api_key_here' and
                   len(self.api_key) > 10)


class SafeBrowsingClient:
    """Google Safe Browsing API client for URL threat detection"""
    
    def __init__(self, config: Optional[SafeBrowsingConfig] = None):
        self.config = config or SafeBrowsingConfig()
        self.cache = {}
        self.cache_ttl = 300  # 5 minutes cache
        
        # Threat types to check
        self.threat_types = [
            "MALWARE",
            "SOCIAL_ENGINEERING", 
            "UNWANTED_SOFTWARE",
            "POTENTIALLY_HARMFUL_APPLICATION"
        ]
        
        # Platform types
        self.platform_types = [
            "WINDOWS",
            "LINUX", 
            "ANDROID",
            "OSX",
            "IOS",
            "ANY_PLATFORM"
        ]
        
        # Threat entry types
        self.threat_entry_types = [
            "URL",
            "EXECUTABLE"
        ]
    
    def _generate_cache_key(self, url: str) -> str:
        """Generate cache key for URL"""
        import hashlib
        return hashlib.md5(url.encode()).hexdigest()
    
    def _is_cache_valid(self, cache_entry: Dict[str, Any]) -> bool:
        """Check if cache entry is still valid"""
        return time.time() - cache_entry.get('timestamp', 0) < self.cache_ttl
    
    def _get_cached_result(self, cache_key: str) -> Optional[Dict[str, Any]]:
        """Get cached result if valid"""
        if cache_key in self.cache:
            entry = self.cache[cache_key]
            if self._is_cache_valid(entry):
                return entry['data']
        return None
    
    def _cache_result(self, cache_key: str, result: Dict[str, Any]) -> None:
        """Cache API result"""
        self.cache[cache_key] = {
            'data': result,
            'timestamp': time.time()
        }
    
    async def check_url_safety(self, url: str) -> Dict[str, Any]:
        """
        Check URL safety using Google Safe Browsing API
        
        Args:
            url: URL to check for threats
            
        Returns:
            Dict containing safety information and threat details
        """
        start_time = time.time()
        
        # Normalize URL
        if not url.startswith(('http://', 'https://')):
            url = f'https://{url}'
        
        # Check cache first
        cache_key = self._generate_cache_key(url)
        cached_result = self._get_cached_result(cache_key)
        if cached_result:
            cached_result['cache_hit'] = True
            cached_result['response_time'] = time.time() - start_time
            return cached_result
        
        # Default result structure
        result = {
            'url': url,
            'safe': True,
            'threats': [],
            'threat_types': [],
            'cache_hit': False,
            'response_time': 0,
            'api_configured': self.config.is_configured(),
            'error': None
        }
        
        # Check if API is configured
        if not self.config.is_configured():
            result['error'] = 'Safe Browsing API not configured'
            result['response_time'] = time.time() - start_time
            return result
        
        try:
            # Prepare API request
            request_body = {
                "client": {
                    "clientId": self.config.client_id,
                    "clientVersion": self.config.client_version
                },
                "threatInfo": {
                    "threatTypes": self.threat_types,
                    "platformTypes": self.platform_types,
                    "threatEntryTypes": self.threat_entry_types,
                    "threatEntries": [
                        {"url": url}
                    ]
                }
            }
            
            # Make API request
            api_url = f"{self.config.base_url}/threatMatches:find?key={self.config.api_key}"
            
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.post(
                    api_url,
                    json=request_body,
                    headers={'Content-Type': 'application/json'}
                )
                
                if response.status_code == 200:
                    api_data = response.json()
                    
                    # Process response
                    matches = api_data.get('matches', [])
                    if matches:
                        result['safe'] = False
                        result['threats'] = matches
                        result['threat_types'] = list(set(
                            match.get('threatType', 'UNKNOWN') for match in matches
                        ))
                    
                    result['api_response'] = api_data
                    
                elif response.status_code == 400:
                    result['error'] = 'Invalid API request format'
                elif response.status_code == 401:
                    result['error'] = 'Invalid API key'
                elif response.status_code == 429:
                    result['error'] = 'API rate limit exceeded'
                else:
                    result['error'] = f'API error: {response.status_code}'
                    
        except httpx.TimeoutException:
            result['error'] = 'Safe Browsing API timeout'
        except httpx.ConnectError:
            result['error'] = 'Cannot connect to Safe Browsing API'
        except Exception as e:
            result['error'] = f'Safe Browsing API error: {str(e)}'
        
        # Calculate response time
        result['response_time'] = time.time() - start_time
        
        # Cache successful results (including safe URLs)
        if not result['error']:
            self._cache_result(cache_key, result)
        
        return result
    
    def get_threat_summary(self, safe_browsing_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate human-readable threat summary from Safe Browsing result
        
        Args:
            safe_browsing_result: Result from check_url_safety
            
        Returns:
            Dict containing threat summary and recommendations
        """
        if not safe_browsing_result.get('api_configured', False):
            return {
                'status': 'unchecked',
                'message': 'Safe Browsing API not configured',
                'risk_level': 'UNKNOWN',
                'recommendations': ['Configure Google Safe Browsing API for enhanced protection']
            }
        
        if safe_browsing_result.get('error'):
            return {
                'status': 'error',
                'message': f"Safe Browsing check failed: {safe_browsing_result['error']}",
                'risk_level': 'UNKNOWN',
                'recommendations': ['Manual verification recommended due to API error']
            }
        
        if safe_browsing_result.get('safe', True):
            return {
                'status': 'safe',
                'message': 'No threats detected by Google Safe Browsing',
                'risk_level': 'LOW',
                'recommendations': ['URL appears safe according to Google Safe Browsing']
            }
        
        # Process threats
        threat_types = safe_browsing_result.get('threat_types', [])
        threat_messages = {
            'MALWARE': 'Contains or distributes malware',
            'SOCIAL_ENGINEERING': 'Phishing or social engineering site',
            'UNWANTED_SOFTWARE': 'Distributes unwanted software',
            'POTENTIALLY_HARMFUL_APPLICATION': 'Contains potentially harmful applications'
        }
        
        threats_found = [threat_messages.get(threat, threat) for threat in threat_types if threat is not None]
        
        return {
            'status': 'threats_detected',
            'message': f"Google Safe Browsing detected threats: {', '.join(threats_found)}",
            'risk_level': 'HIGH',
            'threat_types': threat_types,
            'threat_details': threats_found,
            'recommendations': [
                'AVOID this URL - contains known threats',
                'Do not enter personal information',
                'Report suspicious activity to authorities if needed'
            ]
        }
    
    async def batch_check_urls(self, urls: List[str]) -> Dict[str, Any]:
        """
        Check multiple URLs for threats (with rate limiting)
        
        Args:
            urls: List of URLs to check
            
        Returns:
            Dict containing batch results
        """
        results = {}
        
        # Process URLs with delay to respect rate limits
        for i, url in enumerate(urls):
            if i > 0:
                await asyncio.sleep(0.1)  # Small delay between requests
            
            results[url] = await self.check_url_safety(url)
        
        return {
            'batch_results': results,
            'total_urls': len(urls),
            'safe_urls': sum(1 for r in results.values() if r.get('safe', True)),
            'threat_urls': sum(1 for r in results.values() if not r.get('safe', True)),
            'error_urls': sum(1 for r in results.values() if r.get('error'))
        }