#!/bin/bash
# Quick restart script for CROPSENSUS server

cd "/home/kali/Crop Sensus"
source venv/bin/activate
echo "🌾 Starting CROPSENSUS server..."
echo "Access at: http://localhost:8000"
python run.py
