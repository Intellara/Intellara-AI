# Test-Project.ps1
# Script to run tests for both client and server

param(
    [string]$Target = "all",  # all, client, server
    [switch]$Coverage = $false
)

Write-Host "Running tests for Intellara-AI project..." -ForegroundColor Green

# Check if required tools are installed
if ($Target -eq "all" -or $Target -eq "client") {
    if (!(Get-Command npm -ErrorAction SilentlyContinue)) {
        Write-Host "npm is not installed. Please install Node.js first." -ForegroundColor Yellow
    }
}

if ($Target -eq "all" -or $Target -eq "server") {
    if (!(Get-Command python -ErrorAction SilentlyContinue)) {
        Write-Host "Python is not installed. Please install Python 3.14+ first." -ForegroundColor Yellow
    }
    if (!(Get-Command uv -ErrorAction SilentlyContinue)) {
        Write-Host "uv package manager is not installed. Please run Setup-Project.ps1 first." -ForegroundColor Yellow
    }
}

# Function to run client tests
function Run-Client-Tests {
    param([switch]$Coverage = $false)

    Write-Host "Running client tests..." -ForegroundColor Yellow
    Set-Location -Path "./client"

    if ($Coverage) {
        npm run test -- --coverage
    } else {
        npm run test
    }

    $clientTestResult = $LASTEXITCODE
    Set-Location -Path ".."

    return $clientTestResult
}

# Function to run server tests
function Run-Server-Tests {
    param([switch]$Coverage = $false)

    Write-Host "Running server tests..." -ForegroundColor Yellow
    Set-Location -Path "./server"

    # For Python projects, run tests with pytest or python -m unittest
    if ($Coverage) {
        uv run python -m pytest --cov=.
    } else {
        uv run python -m pytest
    }

    $serverTestResult = $LASTEXITCODE
    Set-Location -Path ".."

    return $serverTestResult
}

# Execute tests based on target
$overallResult = 0

if ($Target -eq "all" -or $Target -eq "server") {
    $serverResult = Run-Server-Tests -Coverage:$Coverage
    if ($serverResult -ne 0) {
        $overallResult = $serverResult
        Write-Host "Server tests failed!" -ForegroundColor Red
    } else {
        Write-Host "Server tests passed!" -ForegroundColor Green
    }
}

if ($Target -eq "all" -or $Target -eq "client") {
    $clientResult = Run-Client-Tests -Coverage:$Coverage
    if ($clientResult -ne 0) {
        $overallResult = $clientResult
        Write-Host "Client tests failed!" -ForegroundColor Red
    } else {
        Write-Host "Client tests passed!" -ForegroundColor Green
    }
}

if ($overallResult -eq 0) {
    Write-Host "All tests completed successfully!" -ForegroundColor Green
} else {
    Write-Host "Some tests failed!" -ForegroundColor Red
    exit $overallResult
}