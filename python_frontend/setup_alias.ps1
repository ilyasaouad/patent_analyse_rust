# PowerShell script to create 'python' alias for the virtual environment
# Run this once to set up the alias in your PowerShell profile

$venvPath = "$PSScriptRoot\venv\Scripts\python.exe"

# Check if virtual environment exists
if (Test-Path $venvPath) {
    Write-Host "✓ Virtual environment found at: $venvPath" -ForegroundColor Green
    
    # Add alias to PowerShell profile
    $profilePath = $PROFILE.CurrentUserAllHosts
    $aliasCommand = "`nSet-Alias -Name python -Value '$venvPath' -Scope Global"
    
    # Create profile if it doesn't exist
    if (!(Test-Path $profilePath)) {
        New-Item -Path $profilePath -ItemType File -Force | Out-Null
        Write-Host "✓ Created PowerShell profile at: $profilePath" -ForegroundColor Green
    }
    
    # Check if alias already exists
    $profileContent = Get-Content $profilePath -Raw -ErrorAction SilentlyContinue
    if ($profileContent -notlike "*python*$venvPath*") {
        Add-Content -Path $profilePath -Value $aliasCommand
        Write-Host "✓ Added 'python' alias to PowerShell profile" -ForegroundColor Green
        Write-Host ""
        Write-Host "IMPORTANT: Restart your PowerShell/Terminal for changes to take effect!" -ForegroundColor Yellow
    } else {
        Write-Host "✓ Alias already exists in profile" -ForegroundColor Green
    }
    
    Write-Host ""
    Write-Host "After restarting PowerShell, you can use:" -ForegroundColor Cyan
    Write-Host "  python main.py" -ForegroundColor White
    Write-Host "  python -m pip install <package>" -ForegroundColor White
    
} else {
    Write-Host "✗ Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please create it first with: py -m venv venv" -ForegroundColor Yellow
}
