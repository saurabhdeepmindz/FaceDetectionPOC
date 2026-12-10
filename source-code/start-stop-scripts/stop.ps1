# Stops the admin application. Data is kept. Usage: .\stop.ps1   (.\stop.ps1 -Wipe also deletes the database and cache volumes)
param([switch]$Wipe)
. "$PSScriptRoot\common.ps1"; Need-Env
if ($Wipe) {
    $a = Read-Host 'This deletes ALL data of this installation. Type YES to continue'
    if ($a -ne 'YES') { Write-Host 'Cancelled.'; exit 1 }
    Run-Compose down -v
} else { Run-Compose down }
Write-Host 'Stopped.'
