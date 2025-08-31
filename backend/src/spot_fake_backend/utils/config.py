#!/usr/bin/env python3
"""
Configuration Module - Application Configuration
Author: Sudarson Roy Pratihar

Handles environment variable loading and application configuration.
"""

import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from config/.env
config_dir = Path(__file__).parent.parent.parent.parent / "config"
env_path = config_dir / ".env"
load_dotenv(env_path)

class GeminiConfig:
    """Configuration class for Gemini AI settings"""
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-pro")
        self.base_url = os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta")
        self.max_tokens = int(os.getenv("MAX_TOKENS", "200"))
        self.temperature = float(os.getenv("TEMPERATURE", "0.3"))
        self.request_timeout = int(os.getenv("REQUEST_TIMEOUT", "45"))
        
    def is_configured(self) -> bool:
        """Check if Gemini is properly configured"""
        return bool(self.api_key)

class AppConfig:
    """Application configuration settings"""
    DEBUG_MODE = os.getenv("DEBUG_MODE", "False").lower() == "true"
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # CORS Configuration
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "*").split(",")
    
    # Rate Limiting
    RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "100"))
    RATE_LIMIT_PERIOD = int(os.getenv("RATE_LIMIT_PERIOD", "60"))
    
    # Analysis Configuration
    DEFAULT_RISK_LEVEL = os.getenv("DEFAULT_RISK_LEVEL", "MEDIUM")
    FALLBACK_CONFIDENCE = os.getenv("FALLBACK_CONFIDENCE", "LOW")
    MAX_BATCH_SIZE = int(os.getenv("MAX_BATCH_SIZE", "10"))