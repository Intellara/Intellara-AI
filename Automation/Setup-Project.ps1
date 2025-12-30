# Setup-Project.ps1
# Script to set up the entire project including client and server

param(
    [string]$Environment = "development"
)

Write-Host "Setting up Intellara-AI project..." -ForegroundColor Green

# Check if Node.js is installed
if (!(Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "Node.js is not installed. Please install Node.js first." -ForegroundColor Red
    exit 1
}

# Check if npm is installed
if (!(Get-Command npm -ErrorAction SilentlyContinue)) {
    Write-Host "npm is not installed. Please install Node.js which includes npm." -ForegroundColor Red
    exit 1
}

# Navigate to client directory and install dependencies
Write-Host "Installing client dependencies..." -ForegroundColor Yellow
Set-Location -Path "./client"
npm install
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install client dependencies" -ForegroundColor Red
    exit 1
}
Write-Host "Client dependencies installed successfully" -ForegroundColor Green

# Navigate back to root and then to server directory
Set-Location -Path "../server"
Write-Host "Installing server dependencies..." -ForegroundColor Yellow
npm install
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install server dependencies" -ForegroundColor Red
    exit 1
}
Write-Host "Server dependencies installed successfully" -ForegroundColor Green

# Return to root directory
Set-Location -Path ".."

# Create environment files if they don't exist
if (!(Test-Path ".env")) {
    Write-Host "Creating .env file..." -ForegroundColor Yellow
    @"
# Intellara-AI Environment Variables

# Server Configuration
PORT=3000
NODE_ENV=$Environment
DB_HOST=localhost
DB_PORT=5432
DB_NAME=intellara_ai
DB_USER=postgres
DB_PASSWORD=postgres

# Client Configuration
REACT_APP_API_URL=http://localhost:3000

# Additional API Keys (if needed)
OPENAI_API_KEY=
"@ | Out-File -FilePath ".env" -Encoding UTF8
    Write-Host ".env file created" -ForegroundColor Green
}

Write-Host "Project setup completed successfully!" -ForegroundColor Green
Write-Host "To start the development servers, run: .\Start-Development.ps1" -ForegroundColor Cyan