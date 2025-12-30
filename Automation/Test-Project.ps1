# Test-Project.ps1
# Script to run tests for both client and server

param(
    [string]$Target = "all",  # all, client, server
    [switch]$Coverage = $false
)

Write-Host "Running tests for Intellara-AI project..." -ForegroundColor Green

$scripts = @()

if ($Target -eq "all" -or $Target -eq "server") {
    $scripts += "cd server && npm test" + $(if ($Coverage) { " -- --coverage" } else { "" })
}

if ($Target -eq "all" -or $Target -eq "client") {
    $scripts += "cd client && npm test" + $(if ($Coverage) { " -- --coverage" } else { "" })
}

if ($scripts.Count -gt 0) {
    $scriptString = ($scripts -join " && ")
    Invoke-Expression $scriptString
} else {
    Write-Host "Invalid target specified. Use 'all', 'client', or 'server'." -ForegroundColor Red
    exit 1
}

Write-Host "Tests completed!" -ForegroundColor Green