"""
AI Burnout Detection System - Main Entry Point
"""
import uvicorn
import subprocess
import sys
import os
import threading
import time

def start_api():
    """Start FastAPI server"""
    from api.app import app
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")

def start_dashboard():
    """Start Streamlit dashboard"""
    time.sleep(2)  # Wait for API to start
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", 
        "src/dashboard/streamlit_app.py",
        "--server.port", "8501",
        "--server.address", "0.0.0.0"
    ])

if __name__ == "__main__":
    print("🔥 Starting AI Burnout Detection System...")
    print("=" * 50)
    print("📊 Dashboard: http://localhost:8501")
    print("🚀 API: http://localhost:8000")
    print("📖 API Docs: http://localhost:8000/docs")
    print("=" * 50)
    
    # Check if model exists, if not suggest training
    if not os.path.exists('models/burnout_predictor.joblib'):
        print("⚠️  No trained model found!")
        print("💡 Run 'python src/models/train_model.py' to train the model first")
        print("🔄 Starting with demo mode (rule-based predictions)")
        print()
    
    try:
        # Start API in a separate thread
        api_thread = threading.Thread(target=start_api, daemon=True)
        api_thread.start()
        
        # Start dashboard in main thread
        start_dashboard()
        
    except KeyboardInterrupt:
        print("\n👋 Shutting down AI Burnout Detection System...")
        sys.exit(0)