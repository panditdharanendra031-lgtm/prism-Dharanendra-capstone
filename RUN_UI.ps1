# PRISM Streamlit UI Launcher - PowerShell Script

Write-Host ""
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host "PRISM - Streamlit Web UI Launcher" -ForegroundColor Cyan
Write-Host "================================================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "This will start the PRISM web interface on http://localhost:8501" -ForegroundColor Green
Write-Host ""

# Get the script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$srcDir = Join-Path $scriptDir "src"

# Navigate to src directory
Set-Location $srcDir

# Check if streamlit_app.py exists
if (-not (Test-Path "streamlit_app.py")) {
    Write-Host "ERROR: streamlit_app.py not found!" -ForegroundColor Red
    Write-Host "Current directory: $PWD" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "[*] Starting Streamlit..." -ForegroundColor Yellow
Write-Host "[*] Location: $PWD" -ForegroundColor Yellow
Write-Host "[*] App file: streamlit_app.py" -ForegroundColor Yellow
Write-Host ""
Write-Host "Open in browser: http://localhost:8501" -ForegroundColor Green
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Cyan
Write-Host ""

# Run streamlit
& streamlit run streamlit_app.py `
    --server.port=8501 `
    --logger.level=error `
    --client.showErrorDetails=false

Read-Host "Press Enter to exit"
