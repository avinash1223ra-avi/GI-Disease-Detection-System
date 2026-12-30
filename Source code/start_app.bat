@echo off
echo Starting GI Disease Detection System...
echo.

REM Check if setup has been run
if not exist "backend\venv" (
    echo Running initial setup...
    python setup.py
    if errorlevel 1 (
        echo Setup failed!
        pause
        exit /b 1
    )
)

REM Start backend in new window
echo Starting backend server...
start "GI Backend" cmd /k "cd backend && venv\Scripts\python app.py"

REM Wait a moment for backend to start
timeout /t 3 /nobreak > nul

REM Start frontend in new window
echo Starting frontend server...
start "GI Frontend" cmd /k "cd frontend && npm start"

echo.
echo Both servers are starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Press any key to exit...
pause > nul