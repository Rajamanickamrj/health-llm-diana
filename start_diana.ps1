# Diana Health Advisor - Quick Launch Script
# This script starts the Diana chat interface

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Diana - Health & Longevity AI" -ForegroundColor Cyan
Write-Host "   Interactive Chat Interface" -ForegroundColor Cyan  
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (-not (Test-Path "venv\Scripts\Activate.ps1")) {
    Write-Host "Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run setup first: .\setup.ps1" -ForegroundColor Yellow
    Write-Host ""
    pause
    exit 1
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

# Check if model exists
$modelPath = "models\phi-3-mini-4k-instruct-q4.gguf"
if (-not (Test-Path $modelPath)) {
    Write-Host ""
    Write-Host "Model not found. It will be downloaded automatically (~2.3GB)" -ForegroundColor Yellow
    Write-Host "This is a one-time download and will take 5-10 minutes..." -ForegroundColor Gray
    Write-Host ""
}

# Start the server
Write-Host ""
Write-Host "Starting Diana..." -ForegroundColor Green
Write-Host ""
Write-Host "Once started, Diana will be available at:" -ForegroundColor Cyan
Write-Host "   Chat Interface: http://localhost:8000" -ForegroundColor White
Write-Host "   API Docs: http://localhost:8000/docs" -ForegroundColor White
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Gray
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Run the application
python main.py

Write-Host ""
Write-Host "Diana has been stopped." -ForegroundColor Yellow
Write-Host ""
