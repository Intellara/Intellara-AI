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

# Check if Python 3.14+ is installed
if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Python is not installed. Please install Python 3.14+ first." -ForegroundColor Red
    exit 1
}

# Check if uv is installed
if (!(Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "uv package manager is not installed. Installing uv..." -ForegroundColor Yellow
    pip install uv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Failed to install uv package manager" -ForegroundColor Red
        exit 1
    }
    Write-Host "uv package manager installed successfully" -ForegroundColor Green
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
uv sync
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install server dependencies" -ForegroundColor Red
    exit 1
}
Write-Host "Server dependencies installed successfully" -ForegroundColor Green

# Return to root directory
Set-Location -Path ".."

# Create client environment file if it doesn't exist
if (!(Test-Path "client/.env.local")) {
    Write-Host "Creating client environment file..." -ForegroundColor Yellow
    @"
NEXT_PUBLIC_API_BASE=http://localhost:8000
NEXT_PUBLIC_SUPABASE_URL=https://YOUR_PROJECT.supabase.co
NEXT_PUBLIC_SUPABASE_ANON_KEY=YOUR_SUPABASE_ANON_KEY
"@ | Out-File -FilePath "client/.env.local" -Encoding UTF8
    Write-Host "Client environment file created at client/.env.local" -ForegroundColor Green
}

# Create server environment file if it doesn't exist
if (!(Test-Path "server/.env")) {
    Write-Host "Creating server environment file..." -ForegroundColor Yellow
    @"
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openai/gpt-4o
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
DEBUG=True
"@ | Out-File -FilePath "server/.env" -Encoding UTF8
    Write-Host "Server environment file created at server/.env" -ForegroundColor Green
}

Write-Host "Project setup completed successfully!" -ForegroundColor Green
Write-Host "To start the development servers, run: .\Start-Development.ps1" -ForegroundColor Cyan