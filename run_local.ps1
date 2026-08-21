# ==============================================================================
# Self-Sovereign Socratic Engine & Living Evidence Graph - Local Dev Launcher
# ==============================================================================
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  Starting Self-Sovereign Socratic Engine Local Stack" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

# 1. Start Backend FastAPI Server
Write-Host "[1/2] Launching FastAPI Backend (Port 8000)..." -ForegroundColor Green
$backendJob = Start-Process -FilePath "py" -ArgumentList "-3.13", "-m", "uvicorn", "src.api.main:app", "--host", "127.0.0.1", "--port", "8000", "--reload" -PassThru -NoNewWindow

Start-Sleep -Seconds 3

# 2. Start Next.js 14 Frontend Dev Server
Write-Host "[2/2] Launching Next.js Frontend (Port 3000)..." -ForegroundColor Green
Set-Location -Path "frontend"
npm run dev

# Cleanup when frontend terminates
Stop-Process -Id $backendJob.Id -ErrorAction SilentlyContinue
