@echo off
echo Starting GI Disease Detection System (Demo Mode)...
echo.

REM Install Python dependencies if needed
if not exist "backend\venv" (
    echo Setting up Python environment...
    cd backend
    python -m venv venv
    venv\Scripts\pip install flask flask-cors flask-jwt-extended werkzeug
    cd ..
)

REM Install Node dependencies if needed
if not exist "frontend\node_modules" (
    echo Installing Node.js dependencies...
    cd frontend
    npm install
    cd ..
)

REM Start backend in demo mode
echo Starting backend server (Demo Mode)...
start "GI Backend Demo" cmd /k "cd backend && venv\Scripts\python app_demo.py"

REM Wait for backend to start
timeout /t 5 /nobreak > nul

REM Start frontend
echo Starting frontend server...
start "GI Frontend" cmd /k "cd frontend && npm start"

echo.
echo Demo system is starting...
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Demo Login Credentials:
echo Email: admin@gidiagnosis.com
echo Password: admin123
echo.
echo Press any key to exit...
pause > nul