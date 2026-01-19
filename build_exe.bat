@echo off
echo ========================================
echo   Building Standalone Executable
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is required to BUILD the executable!
    echo This only needs to be done once on a machine with Python.
    echo After building, the .exe can run on any Windows PC.
    pause
    exit /b 1
)

echo [1/3] Installing PyInstaller...
pip install pyinstaller

echo.
echo [2/3] Building executable...
echo This may take a few minutes...
echo.

pyinstaller --onefile --name="AutoUnzipper" --icon=NONE --add-data "config.json;." auto_unzipper.py

if errorlevel 1 (
    echo.
    echo [ERROR] Build failed!
    pause
    exit /b 1
)

echo.
echo [3/3] Copying files to dist folder...
copy config.json dist\config.json

echo.
echo ========================================
echo   Build Complete!
echo ========================================
echo.
echo Your standalone executable is ready:
echo   Location: dist\AutoUnzipper.exe
echo.
echo To use on another PC:
echo   1. Copy the 'dist' folder to the other PC
echo   2. Edit dist\config.json
echo   3. Run AutoUnzipper.exe
echo.
echo No Python installation needed!
echo.
pause
