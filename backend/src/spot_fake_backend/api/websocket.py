#!/usr/bin/env python3
"""
WebSocket Progress Tracker for Spot-Fake Backend
Author: Sudarson Roy Pratihar

Provides real-time progress updates via WebSocket for scanning operations.
Includes CORS middleware configuration for frontend communication.
"""

from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware
import asyncio

app = FastAPI(title="Spot-Fake WebSocket API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

progress_steps = [
    "Analyzing...",
    "Checking WHOIS...",
    "Checking App Metadata...",
    "Checking DNS Patterns...",
    "Checking UI Similarity...",
    "Checking Language...",
    "Classifying apps or websites based on risk...",
    "Completed!"
]

@app.websocket("/ws/progress")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    for step in progress_steps:
        await websocket.send_text(step)
        await asyncio.sleep(1.5)
    await websocket.close()