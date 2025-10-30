Write-Host "====================================" -ForegroundColor Cyan
Write-Host " Content Repurposer - Gradio UI" -ForegroundColor Cyan
Write-Host "====================================" -ForegroundColor Cyan
Write-Host ""

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

# Check if Gradio is installed
Write-Host "Checking for Gradio..." -ForegroundColor Yellow
$gradioInstalled = python -c "import gradio" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Gradio not found. Installing..." -ForegroundColor Yellow
    pip install gradio
    Write-Host ""
}

# Launch the app
Write-Host ""
Write-Host "Starting Gradio app..." -ForegroundColor Green
Write-Host "The app will open in your browser at http://localhost:7860" -ForegroundColor Green
Write-Host ""
python app_gradio.py

Read-Host "Press Enter to exit"
