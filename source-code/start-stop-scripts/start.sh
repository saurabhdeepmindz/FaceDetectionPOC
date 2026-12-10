#!/usr/bin/env bash
# Starts (and builds if needed) the admin application: database, cache, migrations, admin API, console.
# Usage: ./start.sh            (set FDAPI_PRODUCTION=1 to add the TLS overlay)
. "$(dirname "$0")/common.sh"; need_env
"${COMPOSE[@]}" up -d --build
echo "Waiting for the admin API to be healthy..."
for _ in $(seq 1 60); do
  s="$("${COMPOSE[@]}" ps --format '{{.Service}} {{.Health}}' admin-api 2>/dev/null | awk '{print $2}')"
  [ "$s" = "healthy" ] && break; sleep 3
done
"${COMPOSE[@]}" ps
echo "Console: http://127.0.0.1:$(port_of FDAPI_CONSOLE_PORT || echo 3000)"; echo "(put an HTTPS proxy in front for anyone else)"
mode="real models"; [ "$(port_of PIPELINE_STAND_INS)" = "true" ] && mode="stand-ins"
echo "Device API ($mode): http://127.0.0.1:$(port_of FDAPI_RECOGNITION_PORT || echo 8020)/docs"
echo "First time only: ./first-admin.sh you@your-company.org"
