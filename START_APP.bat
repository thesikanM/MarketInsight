@echo off
REM MarketInsight Startup Script
REM This script starts both the backend and frontend servers

echo.
echo ========================================
echo   MarketInsight - Startup Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js is not installed or not in PATH
    pause
    exit /b 1
)

echo [1/4] Checking dependencies...
echo Python version:
python --version
echo Node.js version:
node --version
echo npm version:
npm --version
echo.

echo [2/4] Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install Python dependencies
    pause
    exit /b 1
)
echo.

echo [3/4] Installing Frontend dependencies...
cd frontend
npm install
if errorlevel 1 (
    echo ERROR: Failed to install npm dependencies
    cd ..
    pause
    exit /b 1
)
cd ..
echo.

echo [4/4] Starting services...
echo.
echo ========================================
echo   Services Starting
echo ========================================
echo.
echo Backend will start on: http://localhost:8000
echo Frontend will start on: http://localhost:5173
echo.
echo Press Ctrl+C to stop all services
echo.

REM Start backend in a new window
start "MarketInsight Backend" cmd /k python main.py

REM Wait a moment for backend to start
timeout /t 3 /nobreak

REM Start frontend in a new window
start "MarketInsight Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo Services started! Opening browser...
timeout /t 5 /nobreak

REM Try to open the frontend in default browser
start http://localhost:5173

echo.
echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo Frontend: http://localhost:5173
echo Backend API: http://localhost:8000
echo Health Check: http://localhost:8000/health
echo.
echo Keep this window open. Press Ctrl+C to stop.
pause
