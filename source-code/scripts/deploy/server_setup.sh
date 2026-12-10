#!/usr/bin/env bash
# One-server setup (R113): for an on-premise or single-VM delivery. Checks the machine, makes swap if there is none, writes a private `.env.deploy` with fresh random secrets (never overwrites one that exists),
# makes the private certificates and prints the commands to start the stack. It does NOT install Docker for you, does not open a firewall port, does not start a tunnel and sends nothing anywhere.
# Run from source-code/ as the user that will run the stack:   CONSOLE_BASE_URL=https://console.example.org bash scripts/deploy/server_setup.sh [--dry-run]
# --dry-run prints what it would do and changes nothing. Guide: Docs/runbook/DEPLOY-ADMIN.md and Docs/runbook/SINGLE-SERVER.md.
set -euo pipefail
umask 077
DRY=0; [ "${1:-}" = "--dry-run" ] && DRY=1
step() { echo "==> $*"; }
act() { if [ "$DRY" = 1 ]; then echo "    (dry run) $*"; else eval "$@"; fi; }
[ -f docker-compose.deploy.yml ] || { echo "Run this from the source-code folder." >&2; exit 2; }
: "${CONSOLE_BASE_URL:?CONSOLE_BASE_URL is required, for example https://console.example.org (no trailing slash)}"
case "$CONSOLE_BASE_URL" in https://*) ;; *) echo "CONSOLE_BASE_URL must start with https://" >&2; exit 2;; esac
case "$CONSOLE_BASE_URL" in */) echo "CONSOLE_BASE_URL must not end with a slash" >&2; exit 2;; esac
command -v openssl >/dev/null || { echo "openssl is needed to make secrets" >&2; exit 2; }

step "Docker and the Compose plugin"
if command -v docker >/dev/null && docker compose version >/dev/null 2>&1; then echo "    found: $(docker --version)"; else
  echo "    Docker 24 or newer with the Compose plugin is not installed. Install it from your distribution or from docs.docker.com, then run this again." >&2; [ "$DRY" = 1 ] || exit 3; fi

step "Memory and swap"
MEM_KB="$(awk '/MemTotal/ {print $2}' /proc/meminfo 2>/dev/null || echo 0)"; SWAP_KB="$(awk '/SwapTotal/ {print $2}' /proc/meminfo 2>/dev/null || echo 0)"
echo "    memory $((MEM_KB / 1024)) MB, swap $((SWAP_KB / 1024)) MB"
[ "$MEM_KB" -ge 3500000 ] 2>/dev/null || echo "    note: 4 GB of memory is advised for the admin application; the device API with real models needs more (see HLD 7)."
if [ "$SWAP_KB" -eq 0 ] 2>/dev/null && [ "$(id -u)" = 0 ]; then
  act "fallocate -l 2G /swapfile && chmod 600 /swapfile && mkswap /swapfile >/dev/null && swapon /swapfile && echo '/swapfile none swap sw 0 0' >> /etc/fstab"
elif [ "$SWAP_KB" -eq 0 ] 2>/dev/null; then echo "    no swap; run as root to add 2 GB, or add it yourself."; fi

step "Settings file .env.deploy"
if [ -f .env.deploy ]; then echo "    .env.deploy exists: left as it is (secrets are never replaced)."; else
  [ -f .env.deploy.example ] || { echo ".env.deploy.example is missing" >&2; exit 2; }
  b64() { openssl rand -base64 "$1" | tr -d '\n'; }
  if [ "$DRY" = 1 ]; then echo "    (dry run) would write .env.deploy (mode 600) with the console address and random values for the six secrets"; else
    {
      sed -e "s|^CONSOLE_BASE_URL=.*|CONSOLE_BASE_URL=$CONSOLE_BASE_URL|" \
          -e "s|^RELEASE=.*|RELEASE=$(date -u +%Y%m%d)|" \
          -e "s|^POSTGRES_PASSWORD=.*|POSTGRES_PASSWORD=$(openssl rand -hex 24)|" \
          -e "s|^FDAPI_APP_PASSWORD=.*|FDAPI_APP_PASSWORD=$(openssl rand -hex 24)|" \
          -e "s|^FDAPI_PLATFORM_PASSWORD=.*|FDAPI_PLATFORM_PASSWORD=$(openssl rand -hex 24)|" \
          -e "s|^FDAPI_RETENTION_PASSWORD=.*|FDAPI_RETENTION_PASSWORD=$(openssl rand -hex 24)|" \
          -e "s|^AUDIT_HMAC_KEY=.*|AUDIT_HMAC_KEY=$(b64 48)|" \
          -e "s|^SECRET_CIPHER_KEY=.*|SECRET_CIPHER_KEY=$(b64 32)|" .env.deploy.example
    } > .env.deploy
    chmod 600 .env.deploy; echo "    written (mode 600). Keep a copy of it in your secret store: the audit key and the cipher key cannot be recovered."; fi
fi

step "Private certificates for the production profile"
if [ -f certs/ca.pem ]; then echo "    certs/ already made."; else act "bash scripts/deploy/make_tls.sh"; fi

step "Next (run these yourself; nothing was started)"
cat <<'EOF'
    docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy up -d --build
    docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy ps
    Then: the first Super Administrator (DEPLOY-ADMIN.md section 5), a reverse proxy with HTTPS for the console address,
    a daily backup (scripts/deploy/backup_db.sh) and a monthly restore test (scripts/deploy/restore_test.sh).
EOF
