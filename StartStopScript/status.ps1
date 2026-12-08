function Show($label, $port, $url) {
    $up = [bool](Get-NetTCPConnection -State Listen -LocalPort $port -ErrorAction SilentlyContinue)
    Write-Host ("{0,-16} {1,-8} {2}" -f $label, $(if ($up) { 'RUNNING' } else { 'stopped' }), $url)
}
Show 'Recognition API' 8000 'http://localhost:8000/docs'
Show 'Portal'          8080 'http://localhost:8080/'
