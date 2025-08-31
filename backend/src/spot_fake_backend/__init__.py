#!/usr/bin/env python3
"""
Spot-Fake Backend Package
Author: Sudarson Roy Pratihar

Main package for the FastAPI URL Safety Analyzer backend service.
Provides comprehensive URL safety analysis with Gemini 2.5 Pro AI integration.
"""

__version__ = "1.0.0"
__author__ = "Sudarson Roy Pratihar"
__description__ = "FastAPI URL Safety Analyzer with Gemini 2.5 Pro AI"

from .api.main import app
from .core.analyzer import URLAnalyzer
from .models.requests import URLAnalysisRequest
from .models.responses import URLAnalysisResponse

__all__ = [
    "app",
    "URLAnalyzer", 
    "URLAnalysisRequest",
    "URLAnalysisResponse"
]