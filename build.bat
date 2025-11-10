@echo off
REM ========================================================================
REM Machine Shop Suite - Desktop Build Script
REM This script builds a complete standalone Windows executable
REM ========================================================================

echo.
echo ========================================================================
echo Machine Shop Suite - Desktop Build Script
echo ========================================================================
echo.

REM Step 1: Check Python installation
echo [1/6] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.11 or higher
    pause
    exit /b 1
)
echo Python found!
echo.

REM Step 2: Install dependencies
echo [2/6] Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed!
echo.

REM Step 3: Clean previous builds
echo [3/6] Cleaning previous builds...
if exist "dist" rmdir /s /q "dist"
if exist "build" rmdir /s /q "build"
echo Clean complete!
echo.

REM Step 4: Build executable with PyInstaller
echo [4/6] Building executable with PyInstaller...
echo This may take a few minutes...
pyinstaller machine_shop_desktop.spec --clean --noconfirm
if errorlevel 1 (
    echo ERROR: PyInstaller build failed
    pause
    exit /b 1
)
echo Executable built successfully!
echo.

REM Step 5: Copy configuration file
echo [5/6] Copying configuration files...
if not exist "config.json" (
    echo Creating default config.json...
    python -c "from config import config; config.save()"
)
copy /Y "config.json" "dist\MachineShopSuite\" >nul
echo Configuration files copied!
echo.

REM Step 6: Instructions for PrusaSlicer
echo [6/6] IMPORTANT: PrusaSlicer Setup
echo.
echo To enable STL slicing, you need to:
echo 1. Download PrusaSlicer from: https://www.prusa3d.com/page/prusaslicer_424/
echo 2. Create a 'slicer' folder in: dist\MachineShopSuite\
echo 3. Copy prusa-slicer-console.exe to: dist\MachineShopSuite\slicer\
echo.
echo Alternatively, set PRUSA_SLICER_PATH in config.json to point to your existing installation
echo.

REM Create slicer folder
if not exist "dist\MachineShopSuite\slicer" mkdir "dist\MachineShopSuite\slicer"
echo Created slicer folder at: dist\MachineShopSuite\slicer\
echo.

REM Create README for slicer
echo Creating slicer setup instructions...
(
    echo PRUSASLICER SETUP INSTRUCTIONS
    echo ================================
    echo.
    echo To enable STL file slicing in Machine Shop Suite, follow these steps:
    echo.
    echo 1. Download PrusaSlicer:
    echo    Visit: https://www.prusa3d.com/page/prusaslicer_424/
    echo    Download the Windows version
    echo.
    echo 2. Extract PrusaSlicer:
    echo    Extract the downloaded archive to any location
    echo.
    echo 3. Copy the executable:
    echo    Find 'prusa-slicer-console.exe' in the PrusaSlicer folder
    echo    Copy it to this 'slicer' folder
    echo.
    echo 4. Your directory structure should look like:
    echo    MachineShopSuite\
    echo      - MachineShopSuite.exe
    echo      - slicer\
    echo          - prusa-slicer-console.exe
    echo.
    echo Alternative: Edit config.json and set the 'slicer' -> 'path' to point
    echo to your existing PrusaSlicer installation
    echo.
) > "dist\MachineShopSuite\slicer\README.txt"

echo.
echo ========================================================================
echo BUILD COMPLETE!
echo ========================================================================
echo.
echo Your application is ready in: dist\MachineShopSuite\
echo.
echo To run the application:
echo 1. Navigate to: dist\MachineShopSuite\
echo 2. Run: MachineShopSuite.exe
echo.
echo Don't forget to set up PrusaSlicer following the instructions above!
echo.
pause
