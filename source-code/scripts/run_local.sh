#!/usr/bin/env bash
# Starts PostgreSQL and Redis (Docker), builds the tables, then runs the admin API (port 8000) and the console (port 3000)
# in the development profile. Run from source-code/ with the backend virtual environment on PATH and the names of .env.example
# set in your shell (see Docs/runbook/RUN-LOCAL.md). Stop with Ctrl+C. No password is stored in this file.
set -euo pipefail
for name in POSTGRES_PASSWORD FDAPI_APP_PASSWORD FDAPI_PLATFORM_PASSWORD FDAPI_RETENTION_PASSWORD AUDIT_HMAC_KEY SECRET_CIPHER_KEY; do
  [ -n "${!name:-}" ] || { echo "Set $name in your shell first (see .env.example)." >&2; exit 1; }
done
PG_PORT="${FDAPI_PG_PORT:-5432}"; API_PORT="${FDAPI_API_PORT:-8000}"; CONSOLE="http://localhost:3000"
docker compose up -d --wait postgres redis
(cd backend && alembic -x owner_url="postgresql+psycopg://fdapi:${POSTGRES_PASSWORD}@127.0.0.1:${PG_PORT}/fdapi" upgrade head)
export ENVIRONMENT=development DOCS_ENABLED=true DATABASE_SSL_MODE=prefer REDIS_TLS=false CONSOLE_BASE_URL="$CONSOLE" CORS_ALLOWED_ORIGINS="$CONSOLE"
export PLATFORM_DATABASE_URL="postgresql+asyncpg://fdapi_platform:${FDAPI_PLATFORM_PASSWORD}@127.0.0.1:${PG_PORT}/fdapi"
export DATABASE_URL="postgresql+asyncpg://fdapi_app:${FDAPI_APP_PASSWORD}@127.0.0.1:${PG_PORT}/fdapi"
export ADMIN_API_ORIGIN="http://127.0.0.1:${API_PORT}"
trap 'kill 0' EXIT
(cd backend && uvicorn apps.admin_api.asgi:app --host 127.0.0.1 --port "$API_PORT") &
(cd frontend && npm run dev) &
wait
