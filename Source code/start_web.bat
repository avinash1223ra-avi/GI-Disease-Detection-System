@echo off
echo ========================================
echo  GI Disease Detection System
echo  Starting Web Application...
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH!
    echo Please install Python from https://www.python.org/
    echo.
    pause
    exit /b 1
)

echo [OK] Python is installed
echo.

REM Navigate to web directory and start server
echo Starting HTTP Server on port 8080...
echo.
echo ========================================
echo  Server Information:
echo  URL: http://localhost:8080
echo  Directory: web/
echo ========================================
echo.
echo Press Ctrl+C to stop the server
echo.

cd web
python -m http.server 8080

pause
