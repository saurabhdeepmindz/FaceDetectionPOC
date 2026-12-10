#!/usr/bin/env bash
# Makes the first Super Administrator on a new database and prints ONE set-up address. Open it once to choose a password.
# Usage: ./first-admin.sh you@your-company.org
. "$(dirname "$0")/common.sh"; need_env
[ -n "${1:-}" ] || { echo "Usage: ./first-admin.sh you@your-company.org"; exit 1; }
"${COMPOSE[@]}" run --rm --no-deps admin-api python scripts/seed_platform_admin.py "$1"
