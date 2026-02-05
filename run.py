"""
Run script for the AI Voice Assistant HR Interview System
"""
import uvicorn
import os
import sys

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║     🎙️  AI Voice Assistant - Virtual HR Interview System     ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    print("Starting server...")
    print("Open http://localhost:8000 in your browser\n")
    
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
