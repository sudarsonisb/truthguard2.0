#!/usr/bin/env python3
"""
FastAPI URL Safety Analyzer - Main API Module
Author: Sudarson Roy Pratihar

A comprehensive FastAPI service for analyzing URL safety and legitimacy.
Provides multi-step analysis including URL structure, pattern detection,
HTTP accessibility, DNS analysis, SSL validation, WHOIS analysis, and Gemini 2.5 Pro LLM-powered assessment.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List
import asyncio
import json
from datetime import datetime
from urllib.parse import urlparse
import google.generativeai as genai
import os

# Import models and core components
from ..models.requests import URLAnalysisRequest
from ..models.responses import URLAnalysisResponse, StepResult, SecurityIndicator
from ..core.analyzer import URLAnalyzer
from ..utils.config import GeminiConfig, AppConfig
from ..utils.safe_browsing import SafeBrowsingConfig

# Load environment variables and configure Gemini AI
gemini_api_key = os.getenv("GEMINI_API_KEY")
if gemini_api_key:
    genai.configure(api_key=gemini_api_key)
else:
    print("Warning: GEMINI_API_KEY not found in environment variables")

# Initialize FastAPI application
app = FastAPI(
    title="URL Safety Analyzer",
    description="FastAPI service that uses Gemini 2.5 Pro to analyze URL safety and legitimacy with WHOIS analysis",
    version="1.0.0"
)

# Add CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Initialize analyzer
analyzer = URLAnalyzer()

@app.get("/")
async def root():
    return {"message": "URL Safety Analyzer API with WHOIS Analysis", "docs": "/docs"}

@app.post("/smart-shield", response_model=URLAnalysisResponse)
async def smart_shield_quick_scan(request: URLAnalysisRequest):
    """Smart Shield - Ultra-fast URL analysis (<1s) with caching and rule-based classifiers
    
    Current Implementation:
    - In-memory caching (5min TTL)
    - Rule-based pattern detection
    - Domain reputation lookup
    - Known safe/malicious domain lists
    
    TODO: ML Integration
    - Replace rule-based classifiers with trained ML models
    - Add feature extraction pipeline
    - Implement ensemble model predictions
    """
    
    try:
        url = request.url.strip()
        
        # Use Smart Shield quick scan method
        shield_result = await analyzer.smart_shield_quick_scan(url)
        
        # Convert to standard response format
        step_results = [
            StepResult(
                step="smart_shield_scan",
                analysis={
                    "scan_type": shield_result.get("scan_type", "smart_shield"),
                    "analysis_methods": shield_result.get("analysis_methods", []),
                    "cache_hit": shield_result.get("cache_hit", False),
                    "response_time": shield_result.get("response_time", 0)
                },
                risk_level=shield_result.get("risk_level", "MEDIUM"),
                findings=shield_result.get("findings", [])
            )
        ]
        
        # Convert security indicators
        security_indicators = [
            SecurityIndicator(
                indicator=indicator,
                severity="HIGH" if shield_result.get("risk_level") == "HIGH" else "MEDIUM",
                details=f"Smart Shield detection: {indicator}"
            )
            for indicator in shield_result.get("security_indicators", [])
        ]
        
        return URLAnalysisResponse(
            url=url,
            overall_safety_rating=shield_result.get("overall_safety_rating", "SUSPICIOUS"),
            risk_level=shield_result.get("risk_level", "MEDIUM"),
            confidence_level=shield_result.get("confidence_level", "MEDIUM"),
            step_results=step_results,
            security_indicators=security_indicators,
            recommendations=shield_result.get("recommendations", ["Exercise caution"]),
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Smart Shield analysis failed: {str(e)}")

@app.post("/safe-browsing-check")
async def safe_browsing_check(request: URLAnalysisRequest):
    """Dedicated Google Safe Browsing API check"""
    
    try:
        url = request.url.strip()
        
        # Perform Safe Browsing analysis
        safe_browsing_result = await analyzer.safe_browsing_analysis(url)
        
        return {
            "url": url,
            "safe_browsing_analysis": safe_browsing_result,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Safe Browsing check failed: {str(e)}")

@app.post("/analyze", response_model=URLAnalysisResponse)
async def analyze_url(request: URLAnalysisRequest):
    """Analyze a URL for safety using multi-step analysis with LLM"""
    
    try:
        url = request.url.strip()
        
        # Step 1: URL Structure Analysis
        structure = analyzer.parse_url_structure(url)
        structure_step = StepResult(
            step="url_structure_analysis",
            analysis=structure,
            risk_level="LOW" if structure.get("subdomain_count", 0) <= 2 else "MEDIUM",
            findings=[
                f"Domain: {structure.get('main_domain', 'unknown')}",
                f"Subdomains: {structure.get('subdomain_count', 0)}",
                f"Protocol: {structure.get('protocol', 'none')}"
            ]
        )
        
        # Step 2: Pattern Analysis
        suspicious_patterns = analyzer.check_suspicious_patterns(url)
        pattern_step = StepResult(
            step="pattern_analysis", 
            analysis={"suspicious_patterns": suspicious_patterns},
            risk_level="HIGH" if suspicious_patterns else "LOW",
            findings=[f"Found suspicious pattern: {p}" for p in suspicious_patterns] or ["No suspicious patterns detected"]
        )
        
        # Step 3: Accessibility Test
        accessibility = await analyzer.test_url_accessibility(url)
        access_step = StepResult(
            step="accessibility_test",
            analysis=accessibility,
            risk_level="LOW" if accessibility.get("accessible") else "MEDIUM", 
            findings=[
                f"Accessible: {accessibility.get('accessible', False)}",
                f"Status: {accessibility.get('status_code', 'N/A')}"
            ]
        )
        
        # Step 4: LLM Analysis
        analysis_data = {
            "url": url,
            "context": request.context,
            "structure": structure,
            "suspicious_patterns": suspicious_patterns,
            "accessibility": accessibility
        }
        
        llm_analysis = await analyzer.analyze_with_llm(analysis_data)
        
        # Compile security indicators
        security_indicators = []
        for concern in llm_analysis.get("key_concerns", []):
            security_indicators.append(SecurityIndicator(
                indicator=concern.get("concern", "Unknown"),
                severity=concern.get("severity", "MEDIUM"),
                details=concern.get("explanation", "No details provided")
            ))
        
        # Determine overall risk level
        risk_levels = [structure_step.risk_level, pattern_step.risk_level, access_step.risk_level, llm_analysis.get("risk_level", "MEDIUM")]
        if "HIGH" in risk_levels:
            overall_risk = "HIGH"
        elif "MEDIUM" in risk_levels:
            overall_risk = "MEDIUM" 
        else:
            overall_risk = "LOW"
        
        return URLAnalysisResponse(
            url=url,
            overall_safety_rating=llm_analysis.get("safety_assessment", "SUSPICIOUS"),
            risk_level=overall_risk,
            confidence_level=llm_analysis.get("confidence", "MEDIUM"),
            step_results=[structure_step, pattern_step, access_step],
            security_indicators=security_indicators,
            recommendations=llm_analysis.get("recommendations", ["Exercise caution"]),
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.post("/comprehensive-analyze", response_model=URLAnalysisResponse)
async def comprehensive_analyze_url(request: URLAnalysisRequest):
    """Comprehensive URL analysis combining technical verification with WHOIS and LLM intelligence"""
    
    try:
        url = request.url.strip()
        parsed_url = urlparse(url if url.startswith(('http://', 'https://')) else f'https://{url}')
        domain = parsed_url.netloc
        
        # Step 1: Run all technical verifications in parallel including WHOIS and Safe Browsing
        technical_tasks = await asyncio.gather(
            analyzer.enhanced_http_analysis(url),
            analyzer.comprehensive_dns_analysis(domain),
            analyzer.ssl_certificate_analysis(url),
            analyzer.whois_analysis(domain),
            analyzer.safe_browsing_analysis(url),
            return_exceptions=True
        )
        
        http_analysis, dns_analysis, ssl_analysis, whois_analysis, safe_browsing_analysis = technical_tasks
        
        # Step 2: Basic analysis (URL structure, patterns)
        structure = analyzer.parse_url_structure(url)
        suspicious_patterns = analyzer.check_suspicious_patterns(url)
        
        # Step 3: Compile comprehensive data for LLM including WHOIS and Safe Browsing
        comprehensive_data = {
            "url": url,
            "context": request.context,
            "url_structure": structure,
            "suspicious_patterns": suspicious_patterns,
            "http_analysis": http_analysis if not isinstance(http_analysis, Exception) else {"error": str(http_analysis)},
            "dns_analysis": dns_analysis if not isinstance(dns_analysis, Exception) else {"error": str(dns_analysis)},
            "ssl_analysis": ssl_analysis if not isinstance(ssl_analysis, Exception) else {"error": str(ssl_analysis)},
            "whois_analysis": whois_analysis if not isinstance(whois_analysis, Exception) else {"error": str(whois_analysis)},
            "safe_browsing_analysis": safe_browsing_analysis if not isinstance(safe_browsing_analysis, Exception) else {"error": str(safe_browsing_analysis)},
        }
        
        # Step 4: Enhanced LLM analysis with WHOIS and Safe Browsing data
        enhanced_llm_prompt = f"""
        Perform comprehensive URL safety analysis using technical verification data including WHOIS information and Google Safe Browsing results.
        
        Data: {json.dumps(comprehensive_data, indent=2, default=str)}
        
        Provide detailed analysis considering:
        - Domain registration age and patterns
        - Registrar reputation and privacy protection
        - Google Safe Browsing threat detection results
        - Technical infrastructure analysis
        - Security indicators from all sources
        
        Respond with valid JSON analysis including final_assessment.
        """

        # Step 5: Get comprehensive LLM analysis
        llm_analysis = await analyzer.analyze_with_llm_comprehensive(enhanced_llm_prompt)
        
        # Step 6: Create step results including WHOIS
        step_results = []
        
        # Technical verification step
        technical_step = StepResult(
            step="technical_verification",
            analysis={
                "http_accessible": (http_analysis.get("accessibility", {}).get("accessible", False) 
                                   if isinstance(http_analysis, dict) else False),
                "dns_resolved": ("A" in dns_analysis.get("dns_records", {}) 
                                if isinstance(dns_analysis, dict) else False),
                "ssl_valid": (ssl_analysis.get("ssl_valid", False) 
                             if isinstance(ssl_analysis, dict) else False),
                "whois_available": ("whois_data" in whois_analysis and not whois_analysis.get("error")
                                   if isinstance(whois_analysis, dict) else False),
                "safe_browsing_checked": ("safe_browsing_result" in safe_browsing_analysis and not safe_browsing_analysis.get("error")
                                         if isinstance(safe_browsing_analysis, dict) else False),
            },
            risk_level="HIGH" if any(isinstance(result, Exception) for result in technical_tasks) else "MEDIUM",
            findings=[
                f"HTTP Analysis: {'Success' if not isinstance(http_analysis, Exception) else 'Failed'}",
                f"DNS Analysis: {'Success' if not isinstance(dns_analysis, Exception) else 'Failed'}",
                f"SSL Analysis: {'Success' if not isinstance(ssl_analysis, Exception) else 'Failed'}",
                f"WHOIS Analysis: {'Success' if not isinstance(whois_analysis, Exception) else 'Failed'}",
                f"Safe Browsing: {'Success' if not isinstance(safe_browsing_analysis, Exception) else 'Failed'}"
            ]
        )
        step_results.append(technical_step)
        
        # WHOIS-specific step
        if isinstance(whois_analysis, dict) and not whois_analysis.get("error"):
            whois_data = whois_analysis.get("whois_data", {})
            reg_analysis = whois_analysis.get("registration_analysis", {})
            
            whois_step = StepResult(
                step="whois_analysis",
                analysis=whois_analysis,
                risk_level="HIGH" if reg_analysis.get("is_new_domain", False) else "LOW",
                findings=[
                    f"Domain Age: {reg_analysis.get('domain_age_years', 'Unknown')} years",
                    f"Registrar: {whois_data.get('registrar', 'Unknown')}",
                    f"Privacy Protection: {'Yes' if reg_analysis.get('has_privacy_protection', False) else 'No'}",
                    f"Creation Date: {whois_data.get('creation_date', 'Unknown')}"
                ]
            )
            step_results.append(whois_step)
        
        # Safe Browsing-specific step
        if isinstance(safe_browsing_analysis, dict) and not safe_browsing_analysis.get("error"):
            safe_browsing_result = safe_browsing_analysis.get("safe_browsing_result", {})
            threat_summary = safe_browsing_analysis.get("threat_summary", {})
            
            safe_browsing_step = StepResult(
                step="safe_browsing_analysis",
                analysis=safe_browsing_analysis,
                risk_level="HIGH" if not safe_browsing_result.get("safe", True) else "LOW",
                findings=[
                    f"Safe Browsing Status: {threat_summary.get('status', 'Unknown')}",
                    f"Risk Level: {threat_summary.get('risk_level', 'Unknown')}",
                    f"API Configured: {'Yes' if safe_browsing_result.get('api_configured', False) else 'No'}",
                    f"Cache Hit: {'Yes' if safe_browsing_result.get('cache_hit', False) else 'No'}",
                    f"Response Time: {safe_browsing_result.get('response_time', 0):.3f}s"
                ]
            )
            step_results.append(safe_browsing_step)
        
        # Step 7: Compile security indicators including WHOIS and Safe Browsing indicators
        security_indicators = []
        
        # Add Safe Browsing security indicators (highest priority)
        if isinstance(safe_browsing_analysis, dict) and not safe_browsing_analysis.get("error"):
            safe_browsing_result = safe_browsing_analysis.get("safe_browsing_result", {})
            threat_summary = safe_browsing_analysis.get("threat_summary", {})
            
            if not safe_browsing_result.get("safe", True):
                threat_types = safe_browsing_result.get("threat_types", [])
                for threat_type in threat_types:
                    security_indicators.append(SecurityIndicator(
                        indicator=f"Google Safe Browsing: {threat_type}",
                        severity="HIGH",
                        details=threat_summary.get('message', f'Threat detected: {threat_type}')
                    ))
            elif safe_browsing_result.get('api_configured', False):
                # Only add positive indicator if API is configured and working
                security_indicators.append(SecurityIndicator(
                    indicator="Google Safe Browsing: Clean",
                    severity="LOW",
                    details="No threats detected by Google Safe Browsing"
                ))
        
        # Add WHOIS-based security indicators
        if isinstance(whois_analysis, dict) and not whois_analysis.get("error"):
            whois_indicators = whois_analysis.get("security_indicators", [])
            for indicator in whois_indicators:
                security_indicators.append(SecurityIndicator(
                    indicator="WHOIS: " + indicator,
                    severity="MEDIUM",
                    details=f"Domain registration analysis: {indicator}"
                ))
        
        # Add technical security indicators
        if (isinstance(http_analysis, dict) and 
            not http_analysis.get("accessibility", {}).get("accessible", False)):
            security_indicators.append(SecurityIndicator(
                indicator="HTTP Inaccessibility", 
                severity="HIGH",
                details="URL is not accessible via HTTP requests"
            ))
            
        if (isinstance(ssl_analysis, dict) and 
            not ssl_analysis.get("ssl_valid", False)):
            security_indicators.append(SecurityIndicator(
                indicator="SSL Certificate Issues",
                severity="HIGH", 
                details=ssl_analysis.get("ssl_error", "SSL certificate validation failed")
            ))
        
        # Step 8: Determine overall risk assessment
        technical_risk = "HIGH" if any(isinstance(result, Exception) for result in technical_tasks) else "MEDIUM"
        llm_risk = llm_analysis.get("final_assessment", {}).get("risk_level", "MEDIUM") if llm_analysis else "MEDIUM"
        
        # Consider WHOIS risk factors
        whois_risk = "LOW"
        if isinstance(whois_analysis, dict) and not whois_analysis.get("error"):
            reg_analysis = whois_analysis.get("registration_analysis", {})
            if reg_analysis.get("is_new_domain", False):
                whois_risk = "HIGH"
            elif reg_analysis.get("has_privacy_protection", False):
                whois_risk = "MEDIUM"
        
        # Consider Safe Browsing risk (highest priority)
        safe_browsing_risk = "LOW"
        if isinstance(safe_browsing_analysis, dict) and not safe_browsing_analysis.get("error"):
            safe_browsing_result = safe_browsing_analysis.get("safe_browsing_result", {})
            if not safe_browsing_result.get("safe", True):
                safe_browsing_risk = "HIGH"  # Google Safe Browsing threats are critical
        
        risk_levels = [technical_risk, llm_risk, whois_risk, safe_browsing_risk]
        if "HIGH" in risk_levels:
            overall_risk = "HIGH"
        elif "MEDIUM" in risk_levels:
            overall_risk = "MEDIUM"
        else:
            overall_risk = "LOW"
        
        # Step 9: Compile recommendations including WHOIS and Safe Browsing-based ones
        recommendations = []
        if llm_analysis and "final_assessment" in llm_analysis:
            recommendations = llm_analysis["final_assessment"].get("recommendations", [])
        
        # Add Safe Browsing-based recommendations (highest priority)
        if isinstance(safe_browsing_analysis, dict) and not safe_browsing_analysis.get("error"):
            threat_summary = safe_browsing_analysis.get("threat_summary", {})
            sb_recommendations = threat_summary.get('recommendations', [])
            if sb_recommendations:
                recommendations.extend(sb_recommendations)
        
        # Add WHOIS-based recommendations
        if isinstance(whois_analysis, dict) and not whois_analysis.get("error"):
            reg_analysis = whois_analysis.get("registration_analysis", {})
            if reg_analysis.get("is_new_domain", False):
                recommendations.append("Exercise caution - domain is very new")
            if reg_analysis.get("has_privacy_protection", False):
                recommendations.append("Verify legitimacy - domain uses privacy protection")
        
        # Add technical recommendations
        if (isinstance(ssl_analysis, dict) and 
            not ssl_analysis.get("ssl_valid", False)):
            recommendations.append("Verify SSL certificate issues before trusting this site")
        if (isinstance(http_analysis, dict) and 
            not http_analysis.get("accessibility", {}).get("accessible", False)):
            recommendations.append("Site is inaccessible - verify URL correctness")
            
        return URLAnalysisResponse(
            url=url,
            overall_safety_rating=llm_analysis.get("final_assessment", {}).get("overall_safety_rating", "SUSPICIOUS") if llm_analysis else "SUSPICIOUS",
            risk_level=overall_risk,
            confidence_level=llm_analysis.get("final_assessment", {}).get("confidence_level", "MEDIUM") if llm_analysis else "MEDIUM",
            step_results=step_results,
            security_indicators=security_indicators,
            recommendations=recommendations,
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Comprehensive analysis failed: {str(e)}")

@app.post("/batch-analyze")
async def batch_analyze_urls(urls: List[str]):
    """Analyze multiple URLs in batch"""
    results = []
    
    for url in urls[:AppConfig.MAX_BATCH_SIZE]:  # Limit to configured batch size
        try:
            request = URLAnalysisRequest(url=url)
            result = await analyze_url(request)
            results.append({"url": url, "result": result, "status": "success"})
        except Exception as e:
            results.append({"url": url, "error": str(e), "status": "failed"})
    
    return {"batch_results": results, "processed_count": len(results)}

@app.get("/health")
async def health_check():
    """Health check endpoint with Gemini and Safe Browsing status"""
    gemini_config = GeminiConfig()
    safe_browsing_config = SafeBrowsingConfig()
    return {
        "status": "healthy", 
        "timestamp": datetime.now().isoformat(),
        "gemini_configured": gemini_config.is_configured(),
        "gemini_model": gemini_config.model_name if gemini_config.is_configured() else "Not configured",
        "safe_browsing_configured": safe_browsing_config.is_configured(),
        "whois_enabled": True
    }

@app.get("/api-status")
async def api_status():
    """Detailed API configuration status"""
    gemini_config = GeminiConfig()
    safe_browsing_config = SafeBrowsingConfig()
    return {
        "gemini_ai": {
            "configured": gemini_config.is_configured(),
            "model": gemini_config.model_name,
            "base_url": gemini_config.base_url,
            "max_tokens": gemini_config.max_tokens,
            "temperature": gemini_config.temperature,
            "api_key_present": bool(gemini_config.api_key)
        },
        "safe_browsing": {
            "configured": safe_browsing_config.is_configured(),
            "base_url": safe_browsing_config.base_url,
            "client_id": safe_browsing_config.client_id,
            "client_version": safe_browsing_config.client_version,
            "api_key_present": bool(safe_browsing_config.api_key and safe_browsing_config.api_key != 'your_safe_browsing_api_key_here')
        },
        "features": {
            "whois_analysis": True,
            "dns_analysis": True,
            "ssl_analysis": True,
            "http_analysis": True,
            "ai_analysis": gemini_config.is_configured(),
            "safe_browsing_analysis": safe_browsing_config.is_configured()
        },
        "environment": {
            "debug_mode": AppConfig.DEBUG_MODE,
            "log_level": AppConfig.LOG_LEVEL,
            "max_batch_size": AppConfig.MAX_BATCH_SIZE
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
