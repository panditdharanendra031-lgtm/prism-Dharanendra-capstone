@echo off
REM PRISM Streamlit UI Launcher - Windows Batch

echo.
echo ================================================================================
echo PRISM - Streamlit Web UI Launcher
echo ================================================================================
echo.
echo This will start the PRISM web interface on http://localhost:8501
echo.

REM Navigate to src directory
cd /d "%~dp0src"

REM Check if streamlit_app.py exists
if not exist "streamlit_app.py" (
    echo ERROR: streamlit_app.py not found!
    echo Current directory: %CD%
    pause
    exit /b 1
)

echo [*] Starting Streamlit...
echo [*] Location: %CD%
echo [*] App file: streamlit_app.py
echo.
echo Open in browser: http://localhost:8501
echo.
echo Press Ctrl+C to stop the server
echo.

REM Run streamlit with explicit settings
streamlit run streamlit_app.py ^
    --server.port=8501 ^
    --logger.level=error ^
    --client.showErrorDetails=false

pause
