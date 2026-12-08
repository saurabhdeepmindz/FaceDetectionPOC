#!/usr/bin/env bash
# PostgreSQL 16 gate (prevention action PA-01): starts a throwaway pgvector container on a free port, creates the
# roles, runs the migrations up, down and up, runs tests/postgres, then removes the container. Passwords are random
# and never written to disk. Run from source-code/ with the backend virtual environment on PATH. Needs Docker.
set -euo pipefail
rnd() { python -c "import secrets;print(secrets.token_hex(12))"; }
P1=$(rnd); P2=$(rnd); P3=$(rnd); PO=$(rnd); NAME=fdapi-pg-gate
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
alembic -x owner_url="${B}postgres:${PO}${H}" downgrade base
alembic -x owner_url="${B}postgres:${PO}${H}" upgrade head
FDAPI_PG_OWNER_URL="${B}postgres:${PO}${H}" FDAPI_PG_APP_URL="${B}fdapi_app:${P1}${H}" \
FDAPI_PG_PLATFORM_URL="${B}fdapi_platform:${P2}${H}" FDAPI_PG_RETENTION_URL="${B}fdapi_retention:${P3}${H}" \
  python -m pytest tests/postgres -p no:cacheprovider
