@echo off
REM Quick Start Script for MarketInsight
REM This script automatically sets up and runs the application

setlocal enabledelayedexpansion

echo.
echo ╔════════════════════════════════════════╗
echo ║   MarketInsight - Quick Start          ║
echo ╚════════════════════════════════════════╝
echo.

REM Get the project directory
set PROJECT_DIR=%~dp0

echo [Step 1] Checking system requirements...
python --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Python not found. Please install Python 3.13+
    pause
    exit /b 1
)
echo ✓ Python found

node --version >nul 2>&1
if errorlevel 1 (
    echo ✗ Node.js not found. Please install Node.js
    pause
    exit /b 1
)
echo ✓ Node.js found

echo.
echo [Step 2] Installing Python dependencies...
cd /d "%PROJECT_DIR%"
pip install -q -r requirements.txt
if errorlevel 1 (
    echo ✗ Failed to install Python dependencies
    pause
    exit /b 1
)
echo ✓ Python dependencies installed

echo.
echo [Step 3] Installing Frontend dependencies...
cd /d "%PROJECT_DIR%frontend"
call npm install --silent
if errorlevel 1 (
    echo ✗ Failed to install npm dependencies
    cd /d "%PROJECT_DIR%"
    pause
    exit /b 1
)
echo ✓ Frontend dependencies installed

echo.
echo [Step 4] Starting services...
echo.
echo ╔════════════════════════════════════════╗
echo ║   Services Starting                    ║
echo ╚════════════════════════════════════════╝
echo.

cd /d "%PROJECT_DIR%"

REM Kill any existing processes on ports 8000 and 5173
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000') do taskkill /pid %%a /f >nul 2>&1
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :5173') do taskkill /pid %%a /f >nul 2>&1

timeout /t 1 /nobreak >nul

REM Start backend
echo Starting Backend Server...
start "MarketInsight Backend" cmd /k "cd /d "%PROJECT_DIR%" && python main.py"

REM Wait for backend to start
timeout /t 4 /nobreak >nul

REM Start frontend
echo Starting Frontend Server...
start "MarketInsight Frontend" cmd /k "cd /d "%PROJECT_DIR%frontend" && npm run dev"

REM Wait for frontend to start
timeout /t 5 /nobreak >nul

echo.
echo ╔════════════════════════════════════════╗
echo ║   ✓ Setup Complete!                    ║
echo ╚════════════════════════════════════════╝
echo.
echo Frontend:     http://localhost:5173
echo Backend API:  http://localhost:8000
echo Health Check: http://localhost:8000/health
echo.
echo Opening browser...
start http://localhost:5173

echo.
echo Keep the backend and frontend windows open.
echo Close them to stop the application.
echo.
pause
