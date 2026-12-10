#!/usr/bin/env bash
# Makes .env.deploy with fresh random secrets. Never overwrites an existing file. Usage: ./init-env.sh [console-address]
# The address is where people open the console (default http://localhost:3000). Mail settings stay empty until IT gives them.
. "$(dirname "$0")/common.sh"
mkdir -p "$(dirname "$ENV_FILE")"
[ -f "$ENV_FILE" ] && { echo ".env.deploy already exists, left as it is."; exit 0; }
rnd() { openssl rand -base64 "$1" | tr -d '\n=+/' | cut -c1-"$2"; }
{
  echo "RELEASE=local"
  echo "CONSOLE_BASE_URL=${1:-http://localhost:3000}"
  echo "POSTGRES_PASSWORD=$(rnd 36 40)"
  echo "FDAPI_APP_PASSWORD=$(rnd 36 40)"
  echo "FDAPI_PLATFORM_PASSWORD=$(rnd 36 40)"
  echo "FDAPI_RETENTION_PASSWORD=$(rnd 36 40)"
  echo "AUDIT_HMAC_KEY=$(rnd 48 48)"
  echo "SECRET_CIPHER_KEY=$(openssl rand -base64 32 | tr -d '\n')"
  echo "FDAPI_API_PORT=${FDAPI_API_PORT:-8000}"; echo "FDAPI_CONSOLE_PORT=${FDAPI_CONSOLE_PORT:-3000}"; echo "FDAPI_RECOGNITION_PORT=${FDAPI_RECOGNITION_PORT:-8020}"
  echo "SMTP_HOST="; echo "SMTP_PORT=587"; echo "SMTP_USERNAME="; echo "SMTP_PASSWORD="; echo "SMTP_FROM="
} > "$ENV_FILE"
chmod 600 "$ENV_FILE" 2>/dev/null || true
echo "Made $ENV_FILE with new secrets. Keep it private; it is never committed."
