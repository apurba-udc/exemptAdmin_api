#!/usr/bin/env python3
"""
Startup script for the Exempt List Management API
"""

import uvicorn
import sys
import os

def main():
    """Start the FastAPI server"""
    try:
        print("Starting Exempt List Management API...")
        print("Server will be available at: http://localhost:2000")
        print("API Documentation: http://localhost:2000/docs")
        print("Press Ctrl+C to stop the server")
        print("-" * 50)
        
        uvicorn.run(
            "main:app",
            host="0.0.0.0",
            port=2000,
            reload=True,  # Enable auto-reload for development
            log_level="info"
        )
        
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
