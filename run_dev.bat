@echo off
REM ========================================================================
REM Machine Shop Suite - Development Mode
REM Run this to test the application before building the executable
REM ========================================================================

echo.
echo ========================================================================
echo Machine Shop Suite - Development Mode
echo ========================================================================
echo.

REM Check if dependencies are installed
echo Checking dependencies...
python -c "import eel" 2>nul
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

echo.
echo Starting application in development mode...
echo.
echo The application will open in your default browser.
echo Press Ctrl+C to stop the application.
echo.

REM Run the application
python desktop_app.py

pause
