# Shows the state of every part and asks the admin API if it is alive.
. "$PSScriptRoot\common.ps1"; Need-Env
Run-Compose ps
try { $r = Invoke-WebRequest -UseBasicParsing -Headers @{ 'X-Forwarded-Proto' = 'https' } "http://127.0.0.1:$(Port-Of FDAPI_API_PORT 8000)/health/live"; "admin API health: HTTP $($r.StatusCode)" } catch { 'admin API not reachable' }
try { $r = Invoke-WebRequest -UseBasicParsing "http://127.0.0.1:$(Port-Of FDAPI_CONSOLE_PORT 3000)/login"; "console: HTTP $($r.StatusCode)" } catch { 'console not reachable' }
