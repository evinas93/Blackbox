@echo off
echo ====================================
echo  Content Repurposer - Gradio UI
echo ====================================
echo.

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if Gradio is installed
python -c "import gradio" 2>nul
if errorlevel 1 (
    echo.
    echo Gradio not found. Installing...
    pip install gradio
    echo.
)

REM Launch the app
echo.
echo Starting Gradio app...
echo.
python app_gradio.py

pause
