# Starts the REAL-DATABASE mode: PostgreSQL + Redis + migrations + recognition API in Docker (needs Docker Desktop).
# Passwords are made once and kept in run\real.env (this laptop only, never committed). Data stays in Docker volumes until stop-real.bat -Wipe.
param([switch]$Wipe)
$ErrorActionPreference = 'Continue'  # docker writes progress to stderr; the exit code is checked instead
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$src = Join-Path $here '..\source-code'
$run = Join-Path $here 'run'; New-Item -ItemType Directory -Force -Path $run | Out-Null
$envFile = Join-Path $run 'real.env'
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) { Write-Host '[ERROR] Docker is not installed or not on PATH'; exit 1 }
function New-Secret { -join ((1..24) | ForEach-Object { '{0:x}' -f (Get-Random -Maximum 16) }) }
if (-not (Test-Path $envFile)) {
    @("POSTGRES_PASSWORD=$(New-Secret)", "FDAPI_APP_PASSWORD=$(New-Secret)", "FDAPI_PLATFORM_PASSWORD=$(New-Secret)", "FDAPI_RETENTION_PASSWORD=$(New-Secret)",
      "AUDIT_HMAC_KEY=$(New-Secret)$(New-Secret)", 'FDAPI_PG_PORT=15432', 'FDAPI_REDIS_PORT=16379', 'FDAPI_API_PORT=18000') | Set-Content -Path $envFile -Encoding ascii
}
Push-Location $src
docker compose -p fdapi-real --env-file $envFile up --build -d
if ($LASTEXITCODE -ne 0) { Pop-Location; Write-Host '[FAIL] docker compose did not start'; exit 1 }
Pop-Location
$ok = $false
for ($i = 0; $i -lt 60 -and -not $ok; $i++) { try { $ok = (Invoke-WebRequest -UseBasicParsing http://127.0.0.1:18000/health/live -TimeoutSec 2).StatusCode -eq 200 } catch { Start-Sleep -Seconds 2 } }
if (-not $ok) { Write-Host '[FAIL] the API did not answer; run: docker compose -p fdapi-real logs api'; exit 1 }
Write-Host '[OK]   real-database mode is up'
Write-Host 'API + Swagger : http://localhost:18000/docs'
Write-Host 'Make a test key: make-test-key.bat   (tenant + key in the real database)'
Write-Host 'Note: the face pipelines need the real models (not installed yet), so enrol/verify/identify answer 503 after the key check passes.'
