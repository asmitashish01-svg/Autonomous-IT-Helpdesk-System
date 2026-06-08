"""
Autonomous IT Helpdesk System

An AI-powered multi-agent solution for automated IT support operations.

Usage:
    from app import app
    app.run()

Or for demo:
    python data/sample_data.py

For more information, see README.md
"""

__version__ = "1.0.0"
__author__ = "HCLTech"
__description__ = "Autonomous IT Helpdesk System with Multi-Agent Architecture"

from core.config import config
from core.logger import setup_logger

logger = setup_logger(__name__)

logger.info(f"Autonomous IT Helpdesk System v{__version__}")
logger.info(f"Environment: {config.app_env}")
