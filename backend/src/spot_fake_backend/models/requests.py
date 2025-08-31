#!/usr/bin/env python3
"""
Request Models - API Request Schemas
Author: Sudarson Roy Pratihar

Pydantic models for API request validation.
"""

from pydantic import BaseModel
from typing import Optional

class URLAnalysisRequest(BaseModel):
    """Request model for URL analysis endpoints"""
    url: str
    context: Optional[str] = None  # Optional context about where the URL came from

class ScanRequest(BaseModel):
    """Legacy request model for scan endpoint"""
    url: str
    appName: str
    scanMode: str
    proAddon: bool
    truthGuard: bool