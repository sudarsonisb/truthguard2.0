#!/usr/bin/env python3
"""
Response Models - API Response Schemas
Author: Sudarson Roy Pratihar

Pydantic models for API response validation and documentation.
"""

from pydantic import BaseModel
from typing import List, Dict, Any

class SecurityIndicator(BaseModel):
    """Security indicator model"""
    indicator: str
    severity: str
    details: str

class StepResult(BaseModel):
    """Analysis step result model"""
    step: str
    analysis: Dict[str, Any]
    risk_level: str
    findings: List[str]

class URLAnalysisResponse(BaseModel):
    """Main URL analysis response model"""
    url: str
    overall_safety_rating: str
    risk_level: str
    confidence_level: str
    step_results: List[StepResult]
    security_indicators: List[SecurityIndicator]
    recommendations: List[str]
    timestamp: str