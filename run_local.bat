@echo off
echo ============================================================
echo   Starting Self-Sovereign Socratic Engine Local Stack
echo ============================================================
echo.
echo [1/2] Starting FastAPI Backend on http://127.0.0.1:8000 ...
start "Socratic Engine Backend API" cmd /k "py -3.13 -m uvicorn src.api.main:app --host 127.0.0.1 --port 8000 --reload"

timeout /t 3 /nobreak >nul

echo [2/2] Starting Next.js Frontend on http://localhost:3000 ...
cd frontend
npm run dev
