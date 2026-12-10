# Starts (and builds if needed) the admin application: database, cache, migrations, admin API, console.
# Usage: .\start.ps1      (set $env:FDAPI_PRODUCTION = '1' first to add the TLS overlay)
. "$PSScriptRoot\common.ps1"; Need-Env
Run-Compose up -d --build
Write-Host 'Waiting for the admin API to be healthy...'
for ($i = 0; $i -lt 60; $i++) {
    $s = (& docker @ComposeArgs ps --format '{{.Health}}' admin-api) -join ''
    if ($s -eq 'healthy') { break }; Start-Sleep -Seconds 3
}
Run-Compose ps
Write-Host "Console: http://127.0.0.1:$(Port-Of FDAPI_CONSOLE_PORT 3000) (put an HTTPS proxy in front for anyone else)"
Write-Host 'First time only: .\first-admin.ps1 you@your-company.org'
