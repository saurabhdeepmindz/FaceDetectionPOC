#!/usr/bin/env bash
# Shows the state of every part and asks the admin API if it is alive.
. "$(dirname "$0")/common.sh"; need_env
"${COMPOSE[@]}" ps
curl -s -o /dev/null -w "admin API health: HTTP %{http_code}\n" -H "X-Forwarded-Proto: https" "http://127.0.0.1:$(port_of FDAPI_API_PORT || echo 8000)/health/live" || echo "admin API not reachable"
curl -s -o /dev/null -w "console: HTTP %{http_code}\n" "http://127.0.0.1:$(port_of FDAPI_CONSOLE_PORT || echo 3000)/login" || echo "console not reachable"
curl -s -o /dev/null -w "device API (stand-ins): HTTP %{http_code}
" "http://127.0.0.1:$(port_of FDAPI_RECOGNITION_PORT || echo 8020)/health/live" || echo "device API not reachable"
