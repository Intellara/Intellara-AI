# Start-Development.ps1
# Script to start both client and server in development mode

param(
    [switch]$Detach = $false
)

Write-Host "Starting Intellara-AI development servers..." -ForegroundColor Green

# Check if concurrently is installed globally
if (!(Get-Command npx -ErrorAction SilentlyContinue)) {
    Write-Host "npm is not accessible. Please ensure Node.js is installed." -ForegroundColor Red
    exit 1
}

# Start both client and server using concurrently
if ($Detach) {
    # Start in background
    Start-Process -FilePath "npx" -ArgumentList "concurrently `"cd server && npm run dev`" `"cd client && npm run dev`"" -NoNewWindow
    Write-Host "Development servers started in background" -ForegroundColor Green
} else {
    # Start in foreground (default)
    Write-Host "Starting server..." -ForegroundColor Yellow
    $serverProcess = Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "cd server && npm run dev" -PassThru

    Start-Sleep -Seconds 2

    Write-Host "Starting client..." -ForegroundColor Yellow
    $clientProcess = Start-Process -FilePath "cmd.exe" -ArgumentList "/c", "cd client && npm run dev" -PassThru

    Write-Host "Both servers started. Press Ctrl+C to stop." -ForegroundColor Green

    # Wait for processes to complete
    do {
        Start-Sleep -Seconds 1
    } until ($serverProcess.HasExited -and $clientProcess.HasExited)
}

Write-Host "Development servers stopped." -ForegroundColor Yellow