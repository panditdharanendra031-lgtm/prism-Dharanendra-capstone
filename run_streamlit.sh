#!/bin/bash
# PRISM Streamlit UI Launcher - Linux/Mac Shell Script

echo "========================================"
echo "PRISM - Streamlit Web UI"
echo "========================================"
echo ""
echo "Starting Streamlit server..."
echo ""
echo "The app will open at: http://localhost:8501"
echo ""

cd "$(dirname "$0")"

if [ ! -f "src/streamlit_app.py" ]; then
    echo "Error: src/streamlit_app.py not found!"
    exit 1
fi

echo "Installing dependencies (if needed)..."
pip install streamlit pandas folium streamlit-folium -q 2>/dev/null

echo ""
echo "Starting server..."
echo "Press Ctrl+C to stop"
echo ""

streamlit run src/streamlit_app.py
