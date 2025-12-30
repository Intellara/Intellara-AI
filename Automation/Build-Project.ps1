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
    if (Test-Path "client/out") {
        Remove-Item -Path "client/out" -Recurse -Force
        Write-Host "Client out directory cleaned" -ForegroundColor Green
    }
}

# Build server
Write-Host "Building server..." -ForegroundColor Yellow
Set-Location -Path "./server"
# For Python FastAPI applications, we typically don't have a build step like Node.js
# Instead, we prepare for deployment by ensuring dependencies are properly installed
Write-Host "Preparing server for $Environment deployment..." -ForegroundColor Yellow
uv sync
if ($LASTEXITCODE -ne 0) {
    Write-Host "Server preparation failed" -ForegroundColor Red
    exit 1
}
Write-Host "Server prepared successfully for deployment" -ForegroundColor Green

# Return to root and then go to client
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
Write-Host "Server is prepared for deployment in the server/ directory" -ForegroundColor Cyan
Write-Host "Client artifacts are in client/build or client/out directory" -ForegroundColor Cyan
Write-Host "For production deployment, ensure environment variables are properly configured." -ForegroundColor Yellow