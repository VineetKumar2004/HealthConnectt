"""
Vercel Serverless Function entry point.
Wraps the existing Flask app for Vercel's Python runtime.
"""
import sys
import os

# Add backend directory to Python path so existing imports work unchanged
backend_dir = os.path.join(os.path.dirname(__file__), '..', 'backend')
sys.path.insert(0, os.path.abspath(backend_dir))

from app import create_app

app = create_app()
