# Makes the first Super Administrator on a new database and prints ONE set-up address. Open it once to choose a password.
# Usage: .\first-admin.ps1 you@your-company.org
param([Parameter(Mandatory)][string]$Email)
. "$PSScriptRoot\common.ps1"; Need-Env
Run-Compose run --rm --no-deps admin-api python scripts/seed_platform_admin.py $Email
