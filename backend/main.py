#!/usr/bin/env python3
"""
Main entry point for the Sign Language AI Backend
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app.main import app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)