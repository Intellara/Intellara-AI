# Build-Project.ps1
# Script to build both client and server

param(
    [string]$Environment = "production",
    [switch]$Clean = $false
)

Write-Host "Building Intellara-AI project for $Environment environment..." -ForegroundColor Green

# Clean build directories if requested
if ($Clean) {
    Write-Host "Cleaning build directories..." -ForegroundColor Yellow
    if (Test-Path "server/dist") {
        Remove-Item -Path "server/dist" -Recurse -Force
        Write-Host "Server dist directory cleaned" -ForegroundColor Green
    }
    if (Test-Path "client/build") {
        Remove-Item -Path "client/build" -Recurse -Force
        Write-Host "Client build directory cleaned" -ForegroundColor Green
    }
}

# Build server
Write-Host "Building server..." -ForegroundColor Yellow
Set-Location -Path "./server"
$env:NODE_ENV = $Environment
npm run build
if ($LASTEXITCODE -ne 0) {
    Write-Host "Server build failed" -ForegroundColor Red
    exit 1
}
Write-Host "Server built successfully" -ForegroundColor Green

# Build client
Set-Location -Path "../client"
Write-Host "Building client..." -ForegroundColor Yellow
npm run build
if ($LASTEXITCODE -ne 0) {
    Write-Host "Client build failed" -ForegroundColor Red
    exit 1
}
Write-Host "Client built successfully" -ForegroundColor Green

# Return to root directory
Set-Location -Path ".."

Write-Host "Project build completed successfully!" -ForegroundColor Green
Write-Host "Server artifacts are in server/dist" -ForegroundColor Cyan
Write-Host "Client artifacts are in client/build" -ForegroundColor Cyan