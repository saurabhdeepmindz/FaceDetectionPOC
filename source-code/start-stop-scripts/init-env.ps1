# Makes .env.deploy with fresh random secrets. Never overwrites an existing file. Usage: .\init-env.ps1 [console-address]
param([string]$ConsoleAddress = 'http://localhost:3000')
. "$PSScriptRoot\common.ps1"
New-Item -ItemType Directory -Force (Split-Path -Parent $EnvFile) | Out-Null
if (Test-Path $EnvFile) { Write-Host '.env.deploy already exists, left as it is.'; exit 0 }
$rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
$bytes = New-Object byte[] 32; $rng.GetBytes($bytes)
$lines = @(
  'RELEASE=local', "CONSOLE_BASE_URL=$ConsoleAddress",
  "POSTGRES_PASSWORD=$(New-Secret 40)", "FDAPI_APP_PASSWORD=$(New-Secret 40)", "FDAPI_PLATFORM_PASSWORD=$(New-Secret 40)", "FDAPI_RETENTION_PASSWORD=$(New-Secret 40)",
  "AUDIT_HMAC_KEY=$(New-Secret 48)", "SECRET_CIPHER_KEY=$([Convert]::ToBase64String($bytes))",
  'FDAPI_API_PORT=8000', 'FDAPI_CONSOLE_PORT=3000',
  'SMTP_HOST=', 'SMTP_PORT=587', 'SMTP_USERNAME=', 'SMTP_PASSWORD=', 'SMTP_FROM='
)
[System.IO.File]::WriteAllLines($EnvFile, $lines)
Write-Host "Made $EnvFile with new secrets. Keep it private; it is never committed."
