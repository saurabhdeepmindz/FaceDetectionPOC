# Starts the demo: recognition API (port 8000) and the portal with admin designs and Swagger (port 8080).
$ErrorActionPreference = 'Stop'
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$py = Join-Path $here '..\source-code\backend\.venv\Scripts\python.exe'
$run = Join-Path $here 'run'
New-Item -ItemType Directory -Force -Path $run | Out-Null
if (-not (Test-Path $py)) { Write-Host "[ERROR] The Python environment is missing: $py (run: cd source-code\backend; uv sync)"; exit 1 }

function Test-Port($port) { [bool](Get-NetTCPConnection -State Listen -LocalPort $port -ErrorAction SilentlyContinue) }
function Start-One($name, $script, $port) {
    if (Test-Port $port) { Write-Host "[SKIP] $name already running on port $port"; return }
    $out = Join-Path $run "$name.log"; $err = Join-Path $run "$name.err.log"
    $p = Start-Process -FilePath $py -ArgumentList @($script, $port) -WorkingDirectory $here -WindowStyle Hidden -PassThru -RedirectStandardOutput $out -RedirectStandardError $err
    Set-Content -Path (Join-Path $run "$name.pid") -Value $p.Id
    for ($i = 0; $i -lt 40 -and -not (Test-Port $port); $i++) { Start-Sleep -Milliseconds 500 }
    if (Test-Port $port) { Write-Host "[OK]   $name started (PID $($p.Id)) on port $port" } else { Write-Host "[FAIL] $name did not start; see $err"; exit 1 }
}
Start-One 'recognition-api' 'demo_server.py' 8000
Start-One 'portal' 'portal_server.py' 8080
Write-Host ''
Write-Host 'Start page      : http://localhost:8080/'
Write-Host 'Swagger (live)  : http://localhost:8000/docs'
Write-Host 'Admin designs   : http://localhost:8080/admin/'
Write-Host 'Stop with       : stop.bat'
