# Start-Development.ps1
# Script to start both client and server in development mode

param(
    [switch]$Detach = $false
)

Write-Host "Starting Intellara-AI development servers..." -ForegroundColor Green

# Check if required tools are installed
if (!(Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "Node.js is not installed. Please install Node.js first." -ForegroundColor Red
    exit 1
}

if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Python is not installed. Please install Python 3.14+ first." -ForegroundColor Red
    exit 1
}

if (!(Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "uv package manager is not installed. Please run Setup-Project.ps1 first." -ForegroundColor Red
    exit 1
}

# Function to start server in background
function Start-Server {
    param([switch]$Background = $false)

    if ($Background) {
        Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "cd server && uv run python main.py" -WindowStyle Hidden
    } else {
        Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "cd server && uv run python main.py"
    }
}

# Function to start client in background
function Start-Client {
    param([switch]$Background = $false)

    if ($Background) {
        Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "cd client && npm run dev" -WindowStyle Hidden
    } else {
        Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "cd client && npm run dev"
    }
}

# Start both client and server
if ($Detach) {
    # Start in background
    Write-Host "Starting server in background..." -ForegroundColor Yellow
    Start-Server -Background
    Start-Sleep -Seconds 2

    Write-Host "Starting client in background..." -ForegroundColor Yellow
    Start-Client -Background

    Write-Host "Development servers started in background" -ForegroundColor Green
    Write-Host "Server will run on http://localhost:8000" -ForegroundColor Cyan
    Write-Host "Client will run on http://localhost:3000" -ForegroundColor Cyan
} else {
    # Start in foreground (default) - use PowerShell jobs for better process management
    Write-Host "Starting server..." -ForegroundColor Yellow
    $serverJob = Start-Job { cmd /c "cd server && uv run python main.py" }

    Start-Sleep -Seconds 3

    Write-Host "Starting client..." -ForegroundColor Yellow
    $clientJob = Start-Job { cmd /c "cd client && npm run dev" }

    Write-Host "Both servers started. Use Get-Job to see job status, and Stop-Job to stop." -ForegroundColor Green
    Write-Host "Server running on http://localhost:8000" -ForegroundColor Cyan
    Write-Host "Client running on http://localhost:3000" -ForegroundColor Cyan
    Write-Host "Press Ctrl+C to stop." -ForegroundColor Yellow

    # Wait for user input to stop
    try {
        Write-Host "Press any key to stop the development servers..." -ForegroundColor Yellow
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    } catch {
        # Handle any errors gracefully
    }

    # Stop the jobs
    Write-Host "Stopping development servers..." -ForegroundColor Yellow
    Stop-Job $serverJob, $clientJob
    Remove-Job $serverJob, $clientJob
}

Write-Host "Development servers stopped." -ForegroundColor Yellow