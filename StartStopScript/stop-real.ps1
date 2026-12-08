# Stops the real-database mode. Data is kept; add -Wipe to delete the database and Redis volumes too.
param([switch]$Wipe)
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$envFile = Join-Path $here 'run\real.env'
Push-Location (Join-Path $here '..\source-code')
if (-not (Test-Path $envFile)) { Write-Host '[--]   real mode was never started'; Pop-Location; exit 0 }
if ($Wipe) { docker compose -p fdapi-real --env-file $envFile down -v; Remove-Item $envFile -Force; Write-Host '[OK]   stopped and wiped' }
else { docker compose -p fdapi-real --env-file $envFile down; Write-Host '[OK]   stopped (data kept)' }
Pop-Location
