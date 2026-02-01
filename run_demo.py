#!/usr/bin/env python3
"""
Quick demo script for AI Burnout Detection System
"""
import subprocess
import sys
import os
import time

def main():
    print("🔥 AI Burnout Detection System - Quick Demo")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return
    
    # Install dependencies
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return
    
    # Generate sample data and train model
    print("\n🤖 Training model with sample data...")
    try:
        subprocess.check_call([sys.executable, "src/models/train_model.py"])
        print("✅ Model trained successfully")
    except subprocess.CalledProcessError:
        print("⚠️ Model training failed, will use demo mode")
    
    # Start the application
    print("\n🚀 Starting application...")
    print("📊 Dashboard: http://localhost:8501")
    print("🚀 API: http://localhost:8000")
    print("📖 API Docs: http://localhost:8000/docs")
    print("\n💡 Press Ctrl+C to stop")
    print("=" * 50)
    
    try:
        subprocess.run([sys.executable, "src/main.py"])
    except KeyboardInterrupt:
        print("\n👋 Demo stopped")

if __name__ == "__main__":
    main()