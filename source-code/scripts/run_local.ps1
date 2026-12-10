# Starts PostgreSQL and Redis (Docker), builds the tables, then runs the admin API (port 8000) and the console (port 3000)
# in the development profile. Run from source-code\ with the backend virtual environment on PATH and the names of .env.example
# set in your shell (see Docs\runbook\RUN-LOCAL.md). Stop with Ctrl+C. No password is stored in this file.
$ErrorActionPreference = 'Stop'
# Read source-code\.env (never committed) into this shell; a name already set in the shell is kept, an empty value is skipped.
$dotenv = Join-Path $PSScriptRoot '..\.env'
if (Test-Path $dotenv) {
  foreach ($line in Get-Content $dotenv) {
    if ($line -match '^\s*([A-Za-z_][A-Za-z0-9_]*)=(.+)$' -and -not [Environment]::GetEnvironmentVariable($Matches[1])) { [Environment]::SetEnvironmentVariable($Matches[1], $Matches[2].Trim().Trim('"')) }
  }
}
foreach ($name in 'POSTGRES_PASSWORD', 'FDAPI_APP_PASSWORD', 'FDAPI_PLATFORM_PASSWORD', 'FDAPI_RETENTION_PASSWORD', 'AUDIT_HMAC_KEY', 'SECRET_CIPHER_KEY') {
  if (-not [Environment]::GetEnvironmentVariable($name)) { throw "Set $name in your shell first (see .env.example)." }
}
$pg = if ($env:FDAPI_PG_PORT) { $env:FDAPI_PG_PORT } else { '5432' }
$apiPort = if ($env:FDAPI_API_PORT) { $env:FDAPI_API_PORT } else { '8000' }
$console = 'http://localhost:3000'
docker compose up -d --wait postgres redis
Push-Location backend
alembic -x "owner_url=postgresql+psycopg://fdapi:$($env:POSTGRES_PASSWORD)@127.0.0.1:$pg/fdapi" upgrade head
Pop-Location
$env:ENVIRONMENT = 'development'; $env:DOCS_ENABLED = 'true'; $env:DATABASE_SSL_MODE = 'prefer'; $env:REDIS_TLS = 'false'
$env:CONSOLE_BASE_URL = $console; $env:CORS_ALLOWED_ORIGINS = $console
$env:PLATFORM_DATABASE_URL = "postgresql+asyncpg://fdapi_platform:$($env:FDAPI_PLATFORM_PASSWORD)@127.0.0.1:$pg/fdapi"
$env:DATABASE_URL = "postgresql+asyncpg://fdapi_app:$($env:FDAPI_APP_PASSWORD)@127.0.0.1:$pg/fdapi"
$env:ADMIN_API_ORIGIN = "http://127.0.0.1:$apiPort"
$api = Start-Process -PassThru -NoNewWindow -WorkingDirectory backend uvicorn -ArgumentList 'apps.admin_api.asgi:app', '--host', '127.0.0.1', '--port', $apiPort
try { Push-Location frontend; npm run dev } finally { Pop-Location; if ($api -and -not $api.HasExited) { Stop-Process -Id $api.Id } }
