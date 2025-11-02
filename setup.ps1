#!/usr/bin/env pwsh
# Quick setup script for the JIRA Agent System

Write-Host "🚀 JIRA Agent System - Quick Setup" -ForegroundColor Cyan
Write-Host ""

# Check Python
Write-Host "Checking Python..." -ForegroundColor Yellow
$pythonVersion = py --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Python not found. Please install Python 3.8+" -ForegroundColor Red
    exit 1
}
Write-Host "✅ $pythonVersion" -ForegroundColor Green

# Check Node.js
Write-Host "Checking Node.js..." -ForegroundColor Yellow
$nodeVersion = node --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Node.js not found. Please install Node.js 16+" -ForegroundColor Red
    exit 1
}
Write-Host "✅ Node.js $nodeVersion" -ForegroundColor Green
Write-Host ""

# Backend setup
Write-Host "📦 Setting up Backend..." -ForegroundColor Cyan
if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    py -m venv .venv
}

Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

Write-Host "Installing Python dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet

if (-not (Test-Path ".env")) {
    Write-Host "Creating .env from example..." -ForegroundColor Yellow
    Copy-Item .env.example .env
    Write-Host "⚠️  Please edit .env and add your API credentials!" -ForegroundColor Yellow
}
Write-Host "✅ Backend setup complete" -ForegroundColor Green
Write-Host ""

# Dashboard setup
Write-Host "📦 Setting up Dashboard..." -ForegroundColor Cyan
Push-Location dashboard

if (-not (Test-Path "node_modules")) {
    Write-Host "Installing npm dependencies..." -ForegroundColor Yellow
    npm install
}

if (-not (Test-Path ".env")) {
    Write-Host "Creating dashboard .env from example..." -ForegroundColor Yellow
    Copy-Item .env.example .env
}

Pop-Location
Write-Host "✅ Dashboard setup complete" -ForegroundColor Green
Write-Host ""

# Summary
Write-Host "🎉 Setup Complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Edit .env and add your credentials (JIRA, GitHub, etc.)"
Write-Host "2. Start the backend:  .\run_uvicorn.ps1"
Write-Host "3. In another terminal, start dashboard:  cd dashboard; npm run dev"
Write-Host ""
Write-Host "Backend will run at:   http://localhost:8000" -ForegroundColor Yellow
Write-Host "Dashboard will run at: http://localhost:5173" -ForegroundColor Yellow
Write-Host ""
Write-Host "For more info, see README.md" -ForegroundColor Gray
