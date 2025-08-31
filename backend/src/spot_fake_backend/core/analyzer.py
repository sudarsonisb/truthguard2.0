#!/usr/bin/env python3
"""
URL Analyzer Core Module
Author: Sudarson Roy Pratihar

Core URL analysis logic including pattern detection, DNS analysis,
SSL validation, and Gemini 2.5 Pro AI integration.
"""

import json
import re
import ssl
import socket
import asyncio
import time
import hashlib
from typing import List, Dict, Any, Optional
from urllib.parse import urlparse
from datetime import datetime, timedelta

import httpx
import dns.resolver
import whois
import google.generativeai as genai

from ..utils.config import GeminiConfig, AppConfig
from ..utils.safe_browsing import SafeBrowsingClient, SafeBrowsingConfig


class URLAnalyzer:
    """Core URL analysis engine with multiple verification methods"""
    
    def __init__(self):
        # Enhanced suspicious patterns for Smart Shield (Rule-based approach)
        # TODO: Replace with ML feature extraction and trained models
        self.suspicious_patterns = [
            r'[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+',  # IP addresses
            r'bit\.ly|tinyurl|t\.co|goo\.gl|short\.link',  # URL shorteners
            r'[a-z0-9]{20,}\.com',  # Random long domains
            r'[^a-zA-Z0-9\-\.]',  # Special characters in domain
            r'(login|secure|account|verify|update).*\.(tk|ml|ga|cf)',  # Suspicious TLDs with keywords
            r'[0-9]{1,3}-[0-9]{1,3}-[0-9]{1,3}-[0-9]{1,3}',  # IP-like patterns with dashes
            r'(paypal|amazon|google|microsoft|apple).*\.(net|org|info|biz)',  # Brand impersonation
        ]
        
        # Smart Shield cache (in-memory)
        self._cache = {}
        self._cache_ttl = 300  # 5 minutes TTL
        
        # Known safe domains for Smart Shield fast path
        self.safe_domains = {
            'google.com', 'youtube.com', 'facebook.com', 'twitter.com', 'instagram.com',
            'linkedin.com', 'github.com', 'stackoverflow.com', 'reddit.com', 'wikipedia.org',
            'amazon.com', 'microsoft.com', 'apple.com', 'netflix.com', 'spotify.com',
            'dropbox.com', 'zoom.us', 'slack.com', 'discord.com', 'twitch.tv'
        }
        
        # Known suspicious patterns for immediate flagging
        self.high_risk_indicators = {
            'malicious_tlds': {'.tk', '.ml', '.ga', '.cf', '.pw'},
            'suspicious_keywords': {'verify', 'secure', 'login', 'account', 'update', 'suspended'},
            'phishing_patterns': ['bit.ly', 'tinyurl', 'short.link']
        }
        
        # Known malicious IP ranges and domains for threat intelligence
        self.threat_intelligence = {
            "malicious_ips": set(),
            "malicious_domains": set(),
            "suspicious_asns": set()
        }
        # Initialize Gemini configuration
        self.gemini_config = GeminiConfig()
        
        # Print all GeminiConfig attributes for debugging
        print("🔧 Gemini Configuration Loaded:")
        print("=" * 50)
        config_vars = vars(self.gemini_config)
        for key, value in config_vars.items():
            if key == 'api_key' and value:
                # Mask API key for security
                masked_value = f"{value[:8]}***{value[-4:]}" if len(value) > 12 else "***"
                print(f"   {key}: {masked_value}")
            else:
                print(f"   {key}: {value}")
        print(f"   is_configured(): {self.gemini_config.is_configured()}")
        print("=" * 50)
        
        # Initialize Safe Browsing client
        self.safe_browsing = SafeBrowsingClient(SafeBrowsingConfig())
        
        # Initialize threat intelligence synchronously
        self._load_basic_threat_intelligence()
        
    def check_suspicious_patterns(self, url: str) -> List[str]:
        """Check URL against suspicious patterns using rule-based detection
        
        Note: This is currently rule-based pattern matching, not ML.
        TODO: Implement actual ML classifiers here.
        """
        found_patterns = []
        for pattern in self.suspicious_patterns:
            if re.search(pattern, url):
                found_patterns.append(pattern)
        return found_patterns
    
    # TODO: ML Classifiers Implementation
    # ================================
    # Future implementation should include:
    # - Feature extraction from URLs (length, entropy, TLD reputation, etc.)
    # - Trained ML models (Random Forest, SVM, Neural Networks)
    # - Model inference pipeline for real-time classification
    # - Model versioning and A/B testing capabilities
    # 
    # Example structure:
    # def extract_ml_features(self, url: str) -> np.array:
    #     """Extract numerical features for ML model input"""
    #     pass
    # 
    # def predict_with_ml(self, features: np.array) -> Dict[str, float]:
    #     """Use trained ML models for threat prediction"""
    #     pass
    # ================================

    def parse_url_structure(self, url: str) -> Dict[str, Any]:
        """Parse URL into components for analysis"""
        try:
            parsed = urlparse(url if url.startswith(('http://', 'https://')) else f'https://{url}')
            
            # Extract subdomain levels
            domain_parts = parsed.netloc.split('.')
            if len(domain_parts) >= 2:
                main_domain = '.'.join(domain_parts[-2:])
                subdomains = domain_parts[:-2] if len(domain_parts) > 2 else []
            else:
                main_domain = parsed.netloc
                subdomains = []
            
            return {
                "protocol": parsed.scheme,
                "full_domain": parsed.netloc,
                "main_domain": main_domain,
                "subdomains": subdomains,
                "subdomain_count": len(subdomains),
                "path": parsed.path,
                "query_params": {param.split('=', 1)[0]: param.split('=', 1)[1] if '=' in param else '' 
                                   for param in parsed.query.split('&') if param},
                "fragment": parsed.fragment
            }
        except Exception as e:
            return {"error": f"URL parsing failed: {str(e)}"}

    async def test_url_accessibility(self, url: str) -> Dict[str, Any]:
        """Test if URL is accessible and gather metadata"""
        try:
            async with httpx.AsyncClient(timeout=10.0, follow_redirects=True) as client:
                response = await client.head(url)
                return {
                    "accessible": True,
                    "status_code": response.status_code,
                    "headers": dict(response.headers),
                    "final_url": str(response.url),
                    "redirected": str(response.url) != url
                }
        except httpx.TimeoutException:
            return {"accessible": False, "error": "Request timeout"}
        except httpx.ConnectError:
            return {"accessible": False, "error": "Connection failed"}
        except Exception as e:
            return {"accessible": False, "error": str(e)}

    async def enhanced_http_analysis(self, url: str) -> Dict[str, Any]:
        """Enhanced real-time HTTP request analysis"""
        results = {
            "url": url,
            "accessibility": {},
            "headers_analysis": {},
            "redirect_chain": [],
            "response_timing": {},
            "content_preview": {},
            "security_headers": {}
        }
        
        try:
            start_time = asyncio.get_event_loop().time()
            
            async with httpx.AsyncClient(
                timeout=15.0, 
                follow_redirects=True,
                verify=True,
                headers={
                    "User-Agent": "URL-Safety-Analyzer/1.0",
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
                }
            ) as client:
                
                response = await client.get(url)
                end_time = asyncio.get_event_loop().time()
                
                results["accessibility"] = {
                    "accessible": True,
                    "status_code": response.status_code,
                    "final_url": str(response.url),
                    "redirected": str(response.url) != url
                }
                
                results["response_timing"] = {
                    "total_time_seconds": end_time - start_time,
                    "performance_rating": "FAST" if end_time - start_time < 2 else "SLOW"
                }
                
                # Analyze security headers
                headers = dict(response.headers)
                results["security_headers"] = {
                    "strict_transport_security": headers.get("strict-transport-security"),
                    "content_security_policy": headers.get("content-security-policy"),
                    "x_frame_options": headers.get("x-frame-options"),
                    "x_content_type_options": headers.get("x-content-type-options"),
                    "x_xss_protection": headers.get("x-xss-protection"),
                    "security_score": self._calculate_security_header_score(headers)
                }
                
        except httpx.TimeoutException:
            results["accessibility"] = {"accessible": False, "error": "Request timeout"}
        except httpx.ConnectError:
            results["accessibility"] = {"accessible": False, "error": "Connection failed"}
        except Exception as e:
            results["accessibility"] = {"accessible": False, "error": str(e)}
            
        return results

    def _calculate_security_header_score(self, headers: Dict[str, str]) -> int:
        """Calculate security header score"""
        score = 0
        security_headers = [
            "strict-transport-security", "content-security-policy", 
            "x-frame-options", "x-content-type-options", "x-xss-protection"
        ]
        for header in security_headers:
            if header in headers:
                score += 1
        return score

    async def comprehensive_dns_analysis(self, domain: str) -> Dict[str, Any]:
        """Comprehensive DNS analysis"""
        results = {
            "domain": domain,
            "dns_records": {},
            "security_analysis": {},
            "reputation_indicators": []
        }
        
        try:
            # A Records (IPv4 addresses)
            try:
                a_records = dns.resolver.resolve(domain, 'A')
                ips = [str(record) for record in a_records]
                results["dns_records"]["A"] = ips
                        
            except dns.resolver.NXDOMAIN:
                results["dns_records"]["error"] = "Domain does not exist"
                return results
            except Exception as e:
                results["dns_records"]["A_error"] = str(e)

            # Security analysis
            results["security_analysis"] = {
                "has_multiple_ips": len(results["dns_records"].get("A", [])) > 1,
                "dns_configuration_score": 5  # Simplified score
            }

        except Exception as e:
            results["error"] = f"DNS analysis failed: {str(e)}"
            
        return results

    async def whois_analysis(self, domain: str) -> Dict[str, Any]:
        """WHOIS domain information analysis"""
        results = {
            "domain": domain,
            "whois_data": {},
            "registration_analysis": {},
            "security_indicators": []
        }
        
        try:
            # Perform WHOIS lookup
            domain_info = await asyncio.to_thread(whois.whois, domain)
            
            # Extract key information
            if domain_info:
                results["whois_data"] = {
                    "registrar": getattr(domain_info, 'registrar', None),
                    "creation_date": str(getattr(domain_info, 'creation_date', None)) if getattr(domain_info, 'creation_date', None) else None,
                    "expiration_date": str(getattr(domain_info, 'expiration_date', None)) if getattr(domain_info, 'expiration_date', None) else None,
                    "updated_date": str(getattr(domain_info, 'updated_date', None)) if getattr(domain_info, 'updated_date', None) else None,
                    "name_servers": getattr(domain_info, 'name_servers', []),
                    "status": getattr(domain_info, 'status', []),
                    "country": getattr(domain_info, 'country', None),
                    "registrant_name": getattr(domain_info, 'name', None),
                    "registrant_org": getattr(domain_info, 'org', None)
                }
                
                # Analyze registration patterns
                creation_date = getattr(domain_info, 'creation_date', None)
                expiration_date = getattr(domain_info, 'expiration_date', None)
                
                if creation_date and expiration_date:
                    # Handle different date formats
                    if isinstance(creation_date, list):
                        creation_date = creation_date[0]
                    if isinstance(expiration_date, list):
                        expiration_date = expiration_date[0]
                    
                    # Calculate domain age
                    if hasattr(creation_date, 'year'):
                        domain_age_years = (datetime.now() - creation_date).days / 365.25
                        
                        results["registration_analysis"] = {
                            "domain_age_years": round(domain_age_years, 2),
                            "is_new_domain": domain_age_years < 1,
                            "is_recently_updated": False,  # Could be enhanced
                            "has_privacy_protection": self._check_privacy_protection(domain_info)
                        }
                        
                        # Security indicators based on WHOIS data
                        if domain_age_years < 0.5:  # Less than 6 months old
                            results["security_indicators"].append("Very new domain (< 6 months)")
                        elif domain_age_years < 1:  # Less than 1 year old
                            results["security_indicators"].append("New domain (< 1 year)")
                        
                        if self._check_privacy_protection(domain_info):
                            results["security_indicators"].append("Domain privacy protection enabled")
                        
                        # Check for suspicious registrar patterns
                        registrar = getattr(domain_info, 'registrar', "")
                        if registrar and any(suspicious in registrar.lower() for suspicious in ['privacy', 'proxy', 'anonymous']):
                            results["security_indicators"].append("Suspicious registrar pattern")
            
            else:
                results["whois_data"]["error"] = "No WHOIS data available"
                
        except Exception as e:
            results["error"] = f"WHOIS lookup failed: {str(e)}"
            # Add fallback analysis
            results["security_indicators"].append("WHOIS lookup unavailable")
            
        return results
    
    def _check_privacy_protection(self, domain_info) -> bool:
        """Check if domain has privacy protection enabled"""
        try:
            registrant_name = getattr(domain_info, 'name', "")
            registrant_org = getattr(domain_info, 'org', "")
            
            privacy_indicators = [
                'privacy', 'private', 'proxy', 'protection', 'redacted',
                'whoisguard', 'domains by proxy', 'contact privacy'
            ]
            
            name_str = str(registrant_name).lower() if registrant_name else ""
            org_str = str(registrant_org).lower() if registrant_org else ""
            
            return any(indicator in name_str or indicator in org_str for indicator in privacy_indicators)
            
        except Exception:
            return False

    async def ssl_certificate_analysis(self, url: str) -> Dict[str, Any]:
        """SSL Certificate validation"""
        results = {
            "url": url,
            "ssl_valid": False,
            "certificate_info": {},
            "security_analysis": {},
            "vulnerability_check": {}
        }
        
        try:
            parsed = urlparse(url)
            hostname = parsed.netloc
            port = 443
            
            # Create SSL context
            context = ssl.create_default_context()
            context.check_hostname = True
            context.verify_mode = ssl.CERT_REQUIRED
            
            # Connect and get certificate
            with socket.create_connection((hostname, port), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                    cert = ssock.getpeercert()
                    
                    results["ssl_valid"] = True
                    results["certificate_info"] = {
                        "subject": str(cert.get('subject', [])) if cert else "Unknown",
                        "issuer": str(cert.get('issuer', [])) if cert else "Unknown",
                        "not_after": cert.get('notAfter') if cert else None,
                    }
                    
                    results["vulnerability_check"] = {
                        "security_score": 8  # Simplified score
                    }

        except ssl.SSLError as e:
            results["ssl_valid"] = False
            results["ssl_error"] = f"SSL Error: {str(e)}"
        except Exception as e:
            results["ssl_valid"] = False
            results["ssl_error"] = f"Connection Error: {str(e)}"
            
        return results

    def _load_basic_threat_intelligence(self) -> None:
        """Load basic threat intelligence synchronously"""
        try:
            # Example malicious domains
            malicious_domains = [
                "malware-example.com",
                "phishing-site.net",
                "suspicious-domain.org"
            ]
            
            # Update threat intelligence
            self.threat_intelligence["malicious_domains"].update(malicious_domains)
            
        except Exception as e:
            print(f"Failed to load basic threat intelligence: {str(e)}")
    
    def _generate_cache_key(self, url: str, analysis_type: str = "quick") -> str:
        """Generate cache key for URL analysis"""
        url_hash = hashlib.md5(f"{url}:{analysis_type}".encode()).hexdigest()
        return f"url_analysis:{url_hash}"
    
    def _get_cached_result(self, cache_key: str) -> Optional[Dict[str, Any]]:
        """Get cached analysis result if still valid"""
        if cache_key in self._cache:
            cached_data = self._cache[cache_key]
            if time.time() - cached_data['timestamp'] < self._cache_ttl:
                return cached_data['result']
            else:
                # Remove expired cache entry
                del self._cache[cache_key]
        return None
    
    def _set_cached_result(self, cache_key: str, result: Dict[str, Any]):
        """Cache analysis result"""
        self._cache[cache_key] = {
            'result': result,
            'timestamp': time.time()
        }
    
    async def smart_shield_quick_scan(self, url: str) -> Dict[str, Any]:
        """Smart Shield - Ultra-fast URL analysis (<1s) with caching and rule-based detection"""
        start_time = time.time()
        
        # Generate cache key
        cache_key = self._generate_cache_key(url, "smart_shield")
        
        # Check cache first
        cached_result = self._get_cached_result(cache_key)
        if cached_result:
            cached_result['cache_hit'] = True
            cached_result['response_time'] = time.time() - start_time
            return cached_result
        
        try:
            # Parse URL for basic analysis
            parsed_url = urlparse(url if url.startswith(('http://', 'https://')) else f'https://{url}')
            domain = parsed_url.netloc.lower()
            
            # Initialize result structure
            result = {
                'url': url,
                'scan_type': 'smart_shield',
                'overall_safety_rating': 'SAFE',
                'risk_level': 'LOW',
                'confidence_level': 'HIGH',
                'analysis_methods': ['cache_lookup', 'pattern_matching', 'domain_reputation'],
                'findings': [],
                'security_indicators': [],
                'recommendations': [],
                'cache_hit': False,
                'response_time': 0
            }
            
            # Fast path: Check known safe domains
            base_domain = '.'.join(domain.split('.')[-2:]) if '.' in domain else domain
            if base_domain in self.safe_domains:
                result['findings'].append(f"Known safe domain: {base_domain}")
                result['recommendations'].append("Domain is well-known and trusted")
                self._set_cached_result(cache_key, result)
                result['response_time'] = time.time() - start_time
                return result
            
            # Safe Browsing API check (cached for performance)
            safe_browsing_result = await self.safe_browsing.check_url_safety(url)
            if safe_browsing_result:
                result['analysis_methods'].append('google_safe_browsing')
                
                # Process Safe Browsing results
                if not safe_browsing_result.get('safe', True):
                    result['overall_safety_rating'] = 'UNSAFE'
                    result['risk_level'] = 'HIGH'
                    result['confidence_level'] = 'HIGH'
                    threat_types = safe_browsing_result.get('threat_types', [])
                    result['findings'].append(f"Google Safe Browsing threats detected: {', '.join(threat_types)}")
                    result['security_indicators'].extend([f"Safe Browsing: {threat}" for threat in threat_types])
                    result['recommendations'].append("AVOID - Google Safe Browsing detected threats")
                    self._set_cached_result(cache_key, result)
                    result['response_time'] = time.time() - start_time
                    return result
                elif safe_browsing_result.get('api_configured', False) and safe_browsing_result.get('safe', True):
                    result['findings'].append("Passed Google Safe Browsing check")
                    result['analysis_methods'].append('safe_browsing_verified')
            
            # Fast path: Check threat intelligence
            if domain in self.threat_intelligence['malicious_domains']:
                result['overall_safety_rating'] = 'UNSAFE'
                result['risk_level'] = 'HIGH'
                result['findings'].append(f"Domain found in threat intelligence: {domain}")
                result['security_indicators'].append("Known malicious domain")
                result['recommendations'].append("AVOID - Domain is known to be malicious")
                self._set_cached_result(cache_key, result)
                result['response_time'] = time.time() - start_time
                return result
            
            # Pattern-based analysis (very fast)
            suspicious_patterns = self.check_suspicious_patterns(url)
            if suspicious_patterns:
                result['overall_safety_rating'] = 'SUSPICIOUS'
                result['risk_level'] = 'HIGH' if len(suspicious_patterns) > 1 else 'MEDIUM'
                result['findings'].extend([f"Suspicious pattern detected: {pattern}" for pattern in suspicious_patterns])
                result['security_indicators'].extend(suspicious_patterns)
                result['recommendations'].append("Exercise caution - suspicious URL patterns detected")
            
            # TODO: ML Classifier Integration Point
            # ===================================
            # This is where actual ML classifiers should be integrated:
            # 1. Extract features from URL
            # 2. Run through trained ML models
            # 3. Combine ML predictions with rule-based results
            # 4. Adjust confidence based on ML model accuracy
            # 
            # Example:
            # ml_features = self.extract_ml_features(url)
            # ml_predictions = self.predict_with_ml(ml_features)
            # result = self._combine_rule_and_ml_results(result, ml_predictions)
            # ===================================
            
            # Quick domain analysis
            domain_analysis = self._quick_domain_analysis(domain)
            result['findings'].extend(domain_analysis['findings'])
            result['security_indicators'].extend(domain_analysis['security_indicators'])
            
            # Adjust risk level based on domain analysis
            if domain_analysis['high_risk']:
                result['overall_safety_rating'] = 'SUSPICIOUS'
                result['risk_level'] = 'HIGH'
                result['recommendations'].append("High-risk domain characteristics detected")
            elif domain_analysis['medium_risk']:
                if result['risk_level'] == 'LOW':
                    result['risk_level'] = 'MEDIUM'
                result['recommendations'].append("Some suspicious domain characteristics detected")
            
            # If no issues found, mark as safe
            if not result['security_indicators']:
                result['findings'].append("No immediate threats detected")
                result['recommendations'].append("URL appears safe based on quick analysis")
            
            # Cache the result
            self._set_cached_result(cache_key, result)
            result['response_time'] = time.time() - start_time
            
            return result
            
        except Exception as e:
            # Fallback result on error
            result = {
                'url': url,
                'scan_type': 'smart_shield',
                'overall_safety_rating': 'SUSPICIOUS',
                'risk_level': 'MEDIUM',
                'confidence_level': 'LOW',
                'findings': [f"Analysis error: {str(e)}"],
                'security_indicators': ['Analysis failure'],
                'recommendations': ['Manual verification recommended due to analysis error'],
                'cache_hit': False,
                'response_time': time.time() - start_time,
                'error': str(e)
            }
            return result
    
    def _quick_domain_analysis(self, domain: str) -> Dict[str, Any]:
        """Quick domain analysis without external API calls"""
        findings = []
        security_indicators = []
        high_risk = False
        medium_risk = False
        
        # Check TLD
        if '.' in domain:
            tld = '.' + domain.split('.')[-1]
            if tld in self.high_risk_indicators['malicious_tlds']:
                findings.append(f"High-risk TLD detected: {tld}")
                security_indicators.append(f"Suspicious TLD: {tld}")
                high_risk = True
        
        # Check for suspicious keywords
        for keyword in self.high_risk_indicators['suspicious_keywords']:
            if keyword in domain.lower():
                findings.append(f"Suspicious keyword in domain: {keyword}")
                security_indicators.append(f"Phishing keyword: {keyword}")
                medium_risk = True
        
        # Check domain length and structure
        if len(domain) > 50:
            findings.append("Unusually long domain name")
            security_indicators.append("Long domain name")
            medium_risk = True
        
        # Check for excessive subdomains
        subdomain_count = domain.count('.') 
        if subdomain_count > 3:
            findings.append(f"Multiple subdomains detected: {subdomain_count}")
            security_indicators.append("Deep subdomain structure")
            medium_risk = True
        
        # Check for IP address patterns
        ip_pattern = re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', domain)
        if ip_pattern:
            findings.append("Direct IP address instead of domain")
            security_indicators.append("IP address usage")
            high_risk = True
        
        return {
            'findings': findings,
            'security_indicators': security_indicators,
            'high_risk': high_risk,
            'medium_risk': medium_risk
        }

    async def safe_browsing_analysis(self, url: str) -> Dict[str, Any]:
        """Comprehensive Safe Browsing API analysis"""
        try:
            # Check URL safety using Google Safe Browsing API
            safe_browsing_result = await self.safe_browsing.check_url_safety(url)
            
            # Get human-readable threat summary
            threat_summary = self.safe_browsing.get_threat_summary(safe_browsing_result)
            
            return {
                "url": url,
                "safe_browsing_result": safe_browsing_result,
                "threat_summary": threat_summary,
                "api_configured": safe_browsing_result.get('api_configured', False),
                "cache_hit": safe_browsing_result.get('cache_hit', False),
                "response_time": safe_browsing_result.get('response_time', 0)
            }
            
        except Exception as e:
            return {
                "url": url,
                "error": f"Safe Browsing analysis failed: {str(e)}",
                "api_configured": False,
                "safe_browsing_result": {},
                "threat_summary": {
                    'status': 'error',
                    'message': f'Safe Browsing check failed: {str(e)}',
                    'risk_level': 'UNKNOWN',
                    'recommendations': ['Manual verification recommended due to API error']
                }
            }

    async def load_threat_intelligence(self) -> None:
        """Load current threat intelligence feeds"""
        try:
            # This would be called later when needed
            # Example malicious domains
            malicious_domains = [
                "malware-example.com",
                "phishing-site.net",
                "suspicious-domain.org"
            ]
            
            # Update threat intelligence
            self.threat_intelligence["malicious_domains"].update(malicious_domains)
            
        except Exception as e:
            print(f"Failed to load threat intelligence: {str(e)}")

    async def analyze_with_llm(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        """Use Gemini 2.5 Pro to analyze URL safety based on collected data"""
        
        # Check if Gemini is configured
        if not self.gemini_config.is_configured():
            return self._fallback_analysis_basic()
        
        # Prepare prompt for Gemini analysis
        prompt = f"""
You are a cybersecurity expert analyzing URL safety. Analyze this URL for safety and legitimacy based on the provided technical data.

URL Analysis Data:
{json.dumps(analysis_data, indent=2)}

Provide analysis in this EXACT JSON format (respond with valid JSON only):
{{
    "safety_assessment": "SAFE|SUSPICIOUS|UNSAFE",
    "risk_level": "LOW|MEDIUM|HIGH",
    "confidence": "LOW|MEDIUM|HIGH",
    "key_concerns": [
        {{
            "concern": "specific concern",
            "severity": "LOW|MEDIUM|HIGH",
            "explanation": "detailed explanation"
        }}
    ],
    "positive_indicators": ["list of positive signs"],
    "negative_indicators": ["list of negative signs"],
    "recommendations": ["specific actions user should take"],
    "reasoning": "detailed explanation of the analysis"
}}

Consider factors like:
- Domain reputation and structure
- Subdomain complexity and patterns  
- URL completeness and parameters
- Accessibility and server response
- Common phishing/malware patterns
- Legitimate business practices

Respond ONLY with valid JSON.
        """

        try:
            # Configure Gemini API key
            genai.configure(api_key=self.gemini_config.api_key)
            
            # Use Gemini 2.5 Pro for analysis
            model = genai.GenerativeModel(self.gemini_config.model_name)
            
            generation_config = genai.types.GenerationConfig(
                max_output_tokens=self.gemini_config.max_tokens,
                temperature=self.gemini_config.temperature,
            )
            
            # Prepare request with role
            contents = [{
                "role": "user",
                "parts": [{"text": prompt}]
            }]
            
            response = await asyncio.to_thread(
                model.generate_content,
                contents,
                generation_config=generation_config
            )
            
            # Check if response has valid content
            if response and hasattr(response, 'candidates') and response.candidates:
                candidate = response.candidates[0]
                
                # Check finish reason for safety issues
                if hasattr(candidate, 'finish_reason'):
                    finish_reason = candidate.finish_reason
                    if finish_reason == 2:  # SAFETY
                        print("Gemini response blocked by safety filters")
                        return self._create_safety_blocked_analysis()
                    elif finish_reason == 3:  # RECITATION
                        print("Gemini response blocked due to recitation")
                        return self._fallback_analysis_basic()
                    elif finish_reason == 4:  # OTHER
                        print("Gemini response blocked for other reasons")
                        return self._fallback_analysis_basic()
                
                # Try to get text content
                if hasattr(response, 'text') and response.text:
                    content = response.text.strip()
                    if content.startswith("```json"):
                        content = content[7:]
                    if content.endswith("```"):
                        content = content[:-3]
                    content = content.strip()
                    
                    return json.loads(content)
                else:
                    print("Gemini response has no valid text content")
                    return self._fallback_analysis_basic()
            else:
                print("Gemini response has no valid candidates")
                return self._fallback_analysis_basic()
                
        except json.JSONDecodeError as e:
            print(f"Gemini JSON parsing error: {str(e)}")
            return self._fallback_analysis_basic()
        except Exception as e:
            print(f"Gemini API error: {str(e)}")
            return self._fallback_analysis_basic()

    async def analyze_with_llm_comprehensive(self, prompt: str) -> Dict[str, Any]:
        """Enhanced Gemini 2.5 Pro analysis with comprehensive technical data"""
        
        # Check if Gemini is configured
        if not self.gemini_config.is_configured():
            return self._fallback_analysis()
        
        try:
            # Configure Gemini API key
            genai.configure(api_key=self.gemini_config.api_key)
            
            # Use Gemini 2.5 Pro for comprehensive analysis
            model = genai.GenerativeModel(self.gemini_config.model_name)
            
            generation_config = genai.types.GenerationConfig(
                max_output_tokens=self.gemini_config.max_tokens,
                temperature=self.gemini_config.temperature,
            )
            
            # Prepare request with role
            contents = [{
                "role": "user",
                "parts": [{"text": prompt}]
            }]
            
            response = await asyncio.to_thread(
                model.generate_content,
                contents,
                generation_config=generation_config
            )
            
            # Check if response has valid content
            if response and hasattr(response, 'candidates') and response.candidates:
                candidate = response.candidates[0]
                
                # Check finish reason for safety issues
                if hasattr(candidate, 'finish_reason'):
                    finish_reason = candidate.finish_reason
                    if finish_reason == 2:  # SAFETY
                        print("Gemini comprehensive analysis blocked by safety filters")
                        return self._create_safety_blocked_comprehensive_analysis()
                    elif finish_reason == 3:  # RECITATION
                        print("Gemini comprehensive analysis blocked due to recitation")
                        return self._fallback_analysis()
                    elif finish_reason == 4:  # OTHER
                        print("Gemini comprehensive analysis blocked for other reasons")
                        return self._fallback_analysis()
                
                # Try to get text content
                if hasattr(response, 'text') and response.text:
                    content = response.text.strip()
                    if content.startswith("```json"):
                        content = content[7:]
                    if content.endswith("```"):
                        content = content[:-3]
                    content = content.strip()
                    
                    return json.loads(content)
                else:
                    print("Gemini comprehensive analysis has no valid text content")
                    return self._fallback_analysis()
            else:
                print("Gemini comprehensive analysis has no valid candidates")
                return self._fallback_analysis()
                
        except json.JSONDecodeError as e:
            print(f"Gemini comprehensive analysis JSON error: {str(e)}")
            return self._fallback_analysis()
        except Exception as e:
            print(f"Gemini comprehensive analysis error: {str(e)}")
            return self._fallback_analysis()

    def _fallback_analysis_basic(self) -> Dict[str, Any]:
        """Fallback analysis for basic LLM method if Gemini fails"""
        return {
            "safety_assessment": "SUSPICIOUS",
            "risk_level": AppConfig.DEFAULT_RISK_LEVEL,
            "confidence": AppConfig.FALLBACK_CONFIDENCE,
            "key_concerns": [
                {
                    "concern": "Gemini AI analysis unavailable",
                    "severity": "MEDIUM",
                    "explanation": "Could not perform advanced AI analysis, relying on technical checks only"
                }
            ],
            "positive_indicators": [],
            "negative_indicators": ["AI analysis unavailable"],
            "recommendations": [
                "Manual verification recommended due to limited analysis",
                "Check Gemini API configuration"
            ],
            "reasoning": "Technical analysis completed but Gemini AI analysis failed"
        }

    def _create_safety_blocked_analysis(self) -> Dict[str, Any]:
        """Create analysis result when Gemini blocks content due to safety filters"""
        return {
            "safety_assessment": "SUSPICIOUS",
            "risk_level": "MEDIUM",
            "confidence": "MEDIUM",
            "key_concerns": [
                {
                    "concern": "Content flagged by AI safety filters",
                    "severity": "MEDIUM",
                    "explanation": "Gemini AI safety filters blocked the analysis, which may indicate suspicious content patterns"
                }
            ],
            "positive_indicators": [],
            "negative_indicators": ["AI safety filter activation"],
            "recommendations": [
                "Exercise caution - content triggered AI safety filters",
                "Manual verification strongly recommended",
                "Consider alternative analysis methods"
            ],
            "reasoning": "Analysis blocked by Gemini safety filters, suggesting potential security concerns"
        }
    
    def _create_safety_blocked_comprehensive_analysis(self) -> Dict[str, Any]:
        """Create comprehensive analysis result when Gemini blocks content due to safety filters"""
        return {
            "final_assessment": {
                "overall_safety_rating": "SUSPICIOUS",
                "risk_level": "MEDIUM",
                "confidence_level": "MEDIUM",
                "key_concerns": [
                    {
                        "concern": "Content flagged by AI safety filters",
                        "severity": "MEDIUM",
                        "explanation": "Gemini AI safety filters blocked the comprehensive analysis, which may indicate suspicious content patterns"
                    }
                ],
                "recommendations": [
                    "Exercise caution - content triggered AI safety filters",
                    "Manual verification strongly recommended",
                    "Consider alternative analysis methods",
                    "Review URL content for potential security issues"
                ],
                "rationale": "Comprehensive analysis blocked by Gemini safety filters, suggesting potential security concerns"
            }
        }

    def _fallback_analysis(self) -> Dict[str, Any]:
        """Fallback analysis if Gemini fails"""
        return {
            "final_assessment": {
                "overall_safety_rating": "SUSPICIOUS",
                "risk_level": AppConfig.DEFAULT_RISK_LEVEL,
                "confidence_level": AppConfig.FALLBACK_CONFIDENCE,
                "key_concerns": [
                    {
                        "concern": "Gemini AI analysis unavailable",
                        "severity": "MEDIUM",
                        "explanation": "Could not perform advanced AI analysis, relying on technical checks only"
                    }
                ],
                "recommendations": [
                    "Manual verification recommended due to limited analysis",
                    "Check Gemini API configuration",
                    "Verify API key is properly set"
                ],
                "rationale": "Technical analysis completed but Gemini AI-powered analysis failed"
            }
        }