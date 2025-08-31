#!/usr/bin/env python3
"""
Legacy FastAPI Application for Spot-Fake Backend
Author: Sudarson Roy Pratihar

Legacy FastAPI application file providing scan endpoints for the spot-fake
project. Handles CORS middleware and scan request processing.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import models and core components
from ..models.requests import ScanRequest
from ..core.scan_logic import run_scan

app = FastAPI(title="Spot-Fake Legacy API")

# Allow frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/scan")
async def scan_endpoint(request: ScanRequest):
    """Legacy scan endpoint for backward compatibility"""
    result = run_scan(
        url=request.url,
        app_name=request.appName,
        mode=request.scanMode,
        pro_addon=request.proAddon,
        truth_guard=request.truthGuard
    )
    return result
