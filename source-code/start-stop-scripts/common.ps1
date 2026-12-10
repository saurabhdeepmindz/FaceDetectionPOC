# Shared by the start/stop scripts of the FaceDetectAPI admin application (Windows). Not run on its own.
$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot
# The secrets file lives outside the repository (never committed or scanned as source); override with $env:FDAPI_ENV_FILE.
$EnvFile = if ($env:FDAPI_ENV_FILE) { $env:FDAPI_ENV_FILE } else { Join-Path $HOME '.fdapi\.env.deploy' }
$ComposeArgs = @('compose', '-f', (Join-Path $Root 'docker-compose.deploy.yml'))
if ($env:FDAPI_PRODUCTION -eq '1' -and (Test-Path (Join-Path $Root 'docker-compose.production.yml'))) {
    $ComposeArgs += @('-f', (Join-Path $Root 'docker-compose.production.yml'))
}
$ComposeArgs += @('--env-file', $EnvFile)
function Need-Env { if (-not (Test-Path $EnvFile)) { Write-Host 'No .env.deploy yet. Run .\init-env.ps1 first.'; exit 1 } }
function Run-Compose { param([Parameter(ValueFromRemainingArguments)]$More) & docker @ComposeArgs @More; if ($LASTEXITCODE -ne 0) { throw "docker compose failed ($LASTEXITCODE)" } }
function New-Secret { param([int]$Length) -join ((48..57 + 65..90 + 97..122) | Get-Random -Count $Length | ForEach-Object { [char]$_ }) }
function Port-Of { param($Name,$Default) $l = Get-Content $EnvFile | Where-Object { $_ -like "$Name=*" } | Select-Object -First 1; if ($l) { $l.Split('=')[1] } else { $Default } }
