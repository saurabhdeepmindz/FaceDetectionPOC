#!/usr/bin/env bash
# Shared by the start/stop scripts of the FaceDetectAPI admin application. Not run on its own.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# The secrets file lives outside the repository (so it can never be committed or scanned as source); override with FDAPI_ENV_FILE.
ENV_FILE="${FDAPI_ENV_FILE:-$HOME/.fdapi/.env.deploy}"
# On Git Bash for Windows, Docker needs Windows-style paths even when path conversion is switched off.
winpath() { if command -v cygpath >/dev/null 2>&1; then cygpath -m "$1"; else printf %s "$1"; fi; }
COMPOSE=(docker compose -f "$(winpath "$ROOT/docker-compose.deploy.yml")")
if [ "${FDAPI_PRODUCTION:-0}" = "1" ] && [ -f "$ROOT/docker-compose.production.yml" ]; then
  COMPOSE+=(-f "$(winpath "$ROOT/docker-compose.production.yml")")
fi
COMPOSE+=(--env-file "$(winpath "$ENV_FILE")")
need_env() { [ -f "$ENV_FILE" ] || { echo "No .env.deploy yet. Run ./init-env.sh first."; exit 1; }; }
port_of() { grep -E "^$1=" "$ENV_FILE" | head -1 | cut -d= -f2; }
