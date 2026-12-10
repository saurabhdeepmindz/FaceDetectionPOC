#!/usr/bin/env bash
# Dashboard speed check: starts a throwaway pgvector container on a free port, creates the roles, migrates up, fills the check log with
# made-up checks (one made-up tenant; counts and times only) and times the dashboard reads, then removes the container.
# Passwords are random and never written to disk. Run from source-code/ with the backend virtual environment on PATH. Needs Docker.
# Usage: bash scripts/db/run_dashboard_speed.sh [rows]   (default 3000000)
set -euo pipefail
rnd() { python -c "import secrets;print(secrets.token_hex(12))"; }
P1=$(rnd); P2=$(rnd); P3=$(rnd); PO=$(rnd); NAME=fdapi-pg-speed
trap 'docker rm -f "$NAME" >/dev/null 2>&1 || true' EXIT
docker rm -f "$NAME" >/dev/null 2>&1 || true
docker run -d --name "$NAME" -p 127.0.0.1::5432 -e POSTGRES_PASSWORD="$PO" -e POSTGRES_DB=fdapi \
  -e FDAPI_APP_PASSWORD="$P1" -e FDAPI_PLATFORM_PASSWORD="$P2" -e FDAPI_RETENTION_PASSWORD="$P3" \
  -v "$(pwd -W 2>/dev/null || pwd)/scripts/db/init_roles.sql:/docker-entrypoint-initdb.d/10_roles.sql:ro" pgvector/pgvector:pg16 >/dev/null
for _ in $(seq 1 40); do
  [ "$(docker exec "$NAME" psql -U postgres -d fdapi -tAc "select count(*) from pg_roles where rolname like 'fdapi_%'" 2>/dev/null)" = "3" ] && break
  sleep 2
done
PORT=$(docker port "$NAME" 5432/tcp | head -1 | sed 's/.*://'); H="@127.0.0.1:$PORT/fdapi"; B="postgresql+psycopg://"
cd backend
alembic -x owner_url="${B}postgres:${PO}${H}" upgrade head
FDAPI_PG_OWNER_URL="${B}postgres:${PO}${H}" FDAPI_PG_APP_URL="${B}fdapi_app:${P1}${H}" python -m scripts.dashboard_speed_check "${1:-3000000}"
