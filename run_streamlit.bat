@echo off
REM PRISM Streamlit UI Launcher - Windows Batch Script

echo ========================================
echo PRISM - Streamlit Web UI
echo ========================================
echo.
echo Starting Streamlit server...
echo.
echo The app will open at: http://localhost:8501
echo.

cd /d "%~dp0"

if not exist "src\streamlit_app.py" (
    echo Error: src/streamlit_app.py not found!
    pause
    exit /b 1
)

echo Installing dependencies (if needed)...
pip install streamlit pandas folium streamlit-folium -q

echo.
echo Starting server...
echo Press Ctrl+C to stop
echo.

streamlit run src/streamlit_app.py

pause
