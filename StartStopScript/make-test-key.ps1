# Creates a tenant and an API key in the real database and prints the key once (only its hash is stored). For local tests only.
param([string]$Name = 'local-test')
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$envFile = Join-Path $here 'run\real.env'
if (-not (Test-Path $envFile)) { Write-Host '[ERROR] start the real mode first: start-real.bat'; exit 1 }
$id = 'k' + (-join ((1..10) | ForEach-Object { '{0:x}' -f (Get-Random -Maximum 16) }))
$secret = -join ((1..32) | ForEach-Object { '{0:x}' -f (Get-Random -Maximum 16) })
$key = "$id.$secret"
$sha = [System.BitConverter]::ToString([System.Security.Cryptography.SHA256]::Create().ComputeHash([Text.Encoding]::UTF8.GetBytes($key))).Replace('-', '').ToLower()
$tenant = [guid]::NewGuid().ToString()
$sql = "INSERT INTO tenants (id,name) VALUES ('$tenant','$Name'); INSERT INTO api_keys (id,tenant_id,key_id,key_hash,scopes,status) VALUES (gen_random_uuid(),'$tenant','$id','$sha','[""enroll"",""recognize""]','active');"
Push-Location (Join-Path $here '..\source-code')
$sql | docker compose -p fdapi-real --env-file $envFile exec -T postgres psql -U fdapi -d fdapi -v ON_ERROR_STOP=1 | Out-Null
$code = $LASTEXITCODE
Pop-Location
if ($code -ne 0) { Write-Host '[FAIL] could not create the key'; exit 1 }
Write-Host "Tenant : $tenant"
Write-Host "API key: $key"
Write-Host 'Use it as the X-API-Key header (Swagger: Authorize). It is shown only now.'
