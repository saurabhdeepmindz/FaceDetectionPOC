# Stops what start.ps1 started: by the saved process numbers, then by port as a safety net.
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$run = Join-Path $here 'run'
foreach ($name in 'recognition-api', 'portal') {
    $pidFile = Join-Path $run "$name.pid"
    if (Test-Path $pidFile) {
        $id = [int](Get-Content $pidFile)
        if (Get-Process -Id $id -ErrorAction SilentlyContinue) { Stop-Process -Id $id -Force; Write-Host "[OK]   stopped $name (PID $id)" } else { Write-Host "[--]   $name was not running" }
        Remove-Item $pidFile -Force
    } else { Write-Host "[--]   $name has no saved process number" }
}
foreach ($port in 8000, 8080) {   # only the processes of this demo: python running our two scripts
    Get-NetTCPConnection -State Listen -LocalPort $port -ErrorAction SilentlyContinue | ForEach-Object {
        $proc = Get-CimInstance Win32_Process -Filter "ProcessId=$($_.OwningProcess)"
        if ($proc.CommandLine -match 'demo_server\.py|portal_server\.py') { Stop-Process -Id $_.OwningProcess -Force; Write-Host "[OK]   stopped leftover on port $port" }
    }
}
