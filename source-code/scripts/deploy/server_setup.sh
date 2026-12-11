#!/usr/bin/env bash
# One-server setup (R113, completed in R116): for an on-premise or single-VM delivery. Checks the machine, makes swap if there is none, writes a private `.env.deploy` with fresh random secrets (never overwrites one that exists),
# makes the private certificates and prints the commands to start the stack. Without a flag it does NOT install Docker, does not open a firewall port, does not start a tunnel and sends nothing anywhere.
# Three steps exist only when you ask for them: --install-docker (Debian or Ubuntu, root, from the distribution's own packages), --swap-gb N (root; size of the swap file made when there is no swap, default 2)
# and --tunnel (a Cloudflare tunnel; needs cloudflared already installed and TUNNEL_TOKEN_FILE pointing to a file that holds the tunnel token; the token is never printed).
# Run from source-code/ as the user that will run the stack:   CONSOLE_BASE_URL=https://console.example.org bash scripts/deploy/server_setup.sh [--dry-run] [--install-docker] [--swap-gb N] [--tunnel]
# --dry-run prints what it would do and changes nothing. Guide: Docs/runbook/DEPLOY-ADMIN.md and Docs/runbook/SINGLE-SERVER.md.
set -euo pipefail
umask 077
DRY=0; INSTALL_DOCKER=0; TUNNEL=0; SWAP_GB=2
while [ $# -gt 0 ]; do
  case "$1" in
    --dry-run) DRY=1;;
    --install-docker) INSTALL_DOCKER=1;;
    --tunnel) TUNNEL=1;;
    --swap-gb) [ $# -ge 2 ] || { echo "--swap-gb needs a number" >&2; exit 2; }; SWAP_GB="$2"; shift;;
    *) echo "Unknown option: $1" >&2; exit 2;;
  esac
  shift
done
case "$SWAP_GB" in ''|*[!0-9]*) echo "--swap-gb needs a whole number of gigabytes" >&2; exit 2;; esac
[ "$SWAP_GB" -ge 1 ] && [ "$SWAP_GB" -le 64 ] || { echo "--swap-gb must be between 1 and 64" >&2; exit 2; }
step() { echo "==> $*"; }
act() { if [ "$DRY" = 1 ]; then echo "    (dry run) $*"; else eval "$@"; fi; }
[ -f docker-compose.deploy.yml ] || { echo "Run this from the source-code folder." >&2; exit 2; }
: "${CONSOLE_BASE_URL:?CONSOLE_BASE_URL is required, for example https://console.example.org (no trailing slash)}"
case "$CONSOLE_BASE_URL" in https://*) ;; *) echo "CONSOLE_BASE_URL must start with https://" >&2; exit 2;; esac
case "$CONSOLE_BASE_URL" in */) echo "CONSOLE_BASE_URL must not end with a slash" >&2; exit 2;; esac
command -v openssl >/dev/null || { echo "openssl is needed to make secrets" >&2; exit 2; }

step "Docker and the Compose plugin"
if command -v docker >/dev/null && docker compose version >/dev/null 2>&1; then echo "    found: $(docker --version)"
elif [ "$INSTALL_DOCKER" = 1 ]; then
  if [ "$DRY" != 1 ]; then
    [ "$(id -u)" = 0 ] || { echo "--install-docker needs root" >&2; exit 2; }
    command -v apt-get >/dev/null || { echo "--install-docker works on Debian or Ubuntu only; install Docker yourself from docs.docker.com" >&2; exit 3; }
  fi
  act "apt-get update -qq && apt-get install -y -qq docker.io docker-compose-v2 && systemctl enable --now docker"
else
  echo "    Docker 24 or newer with the Compose plugin is not installed. Install it from your distribution or from docs.docker.com, then run this again." >&2; [ "$DRY" = 1 ] || exit 3; fi

step "Memory and swap"
MEM_KB="$(awk '/MemTotal/ {print $2}' /proc/meminfo 2>/dev/null || echo 0)"; SWAP_KB="$(awk '/SwapTotal/ {print $2}' /proc/meminfo 2>/dev/null || echo 0)"
echo "    memory $((MEM_KB / 1024)) MB, swap $((SWAP_KB / 1024)) MB"
[ "$MEM_KB" -ge 3500000 ] 2>/dev/null || echo "    note: 4 GB of memory is advised for the admin application; the device API with real models needs more (see HLD 7)."
if [ "$SWAP_KB" -eq 0 ] 2>/dev/null && [ "$(id -u)" = 0 ]; then
  act "fallocate -l ${SWAP_GB}G /swapfile && chmod 600 /swapfile && mkswap /swapfile >/dev/null && swapon /swapfile && echo '/swapfile none swap sw 0 0' >> /etc/fstab"
elif [ "$SWAP_KB" -eq 0 ] 2>/dev/null; then echo "    no swap; run as root to add ${SWAP_GB} GB, or add it yourself."; fi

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

if [ "$TUNNEL" = 1 ]; then
  step "Cloudflare tunnel (you asked for it)"
  if [ "$DRY" = 1 ]; then echo "    (dry run) would register the tunnel with cloudflared using the token in TUNNEL_TOKEN_FILE"; else
    command -v cloudflared >/dev/null || { echo "    cloudflared is not installed; install it from developers.cloudflare.com, then run this again with --tunnel" >&2; exit 3; }
    [ -n "${TUNNEL_TOKEN_FILE:-}" ] && [ -f "$TUNNEL_TOKEN_FILE" ] || { echo "    TUNNEL_TOKEN_FILE must name a file that holds the tunnel token" >&2; exit 2; }
    cloudflared service install "$(cat "$TUNNEL_TOKEN_FILE")" >/dev/null && echo "    tunnel service installed (token not shown)."
  fi
fi

step "Next (run these yourself; nothing was started)"
cat <<'EOF'
    docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy up -d --build
    docker compose -f docker-compose.deploy.yml -f docker-compose.production.yml --env-file .env.deploy ps
    Then: the first Super Administrator (DEPLOY-ADMIN.md section 5), a reverse proxy with HTTPS for the console address,
    a daily backup (scripts/deploy/backup_db.sh) and a monthly restore test (scripts/deploy/restore_test.sh).
EOF
