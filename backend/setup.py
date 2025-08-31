#!/usr/bin/env python3
"""
Setup configuration for Spot-Fake Backend
Author: Sudarson Roy Pratihar

Package setup for the FastAPI URL Safety Analyzer backend service.
"""

from setuptools import setup, find_packages

with open("docs/README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("config/requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="spot-fake-backend",
    version="1.0.0",
    author="Sudarson Roy Pratihar",
    author_email="author@example.com",
    description="FastAPI URL Safety Analyzer with Gemini 2.5 Pro AI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/author/spot-fake",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Security",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.13",
    ],
    python_requires=">=3.13",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-asyncio>=0.21.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.991"
        ]
    },
    entry_points={
        "console_scripts": [
            "spot-fake-server=spot_fake_backend.api.main:app",
        ],
    },
)