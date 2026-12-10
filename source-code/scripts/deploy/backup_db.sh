#!/usr/bin/env bash
# Database backup (R111): one PostgreSQL dump of the FDAPI database, checked, with a row-count manifest, old copies removed.
# Run from source-code/ on the server (cron or a systemd timer, once a day):  bash scripts/deploy/backup_db.sh
# The dump holds face templates and personal data: it is made readable by its owner only, must go to a folder OUTSIDE the project and on the same India-hosted server or volume,
# and may be encrypted (BACKUP_PASSPHRASE_FILE). Never put a dump in git, in a ticket or in a chat.
# Settings (environment): BACKUP_DIR (required, absolute), BACKUP_KEEP_DAYS (default 14, 1 to 365), COMPOSE_FILES (default "-f docker-compose.deploy.yml -f docker-compose.production.yml"),
#   POSTGRES_SERVICE (default postgres), DB_NAME (default fdapi), DB_USER (default fdapi), BACKUP_PASSPHRASE_FILE (optional: a file holding the passphrase; the dump is then encrypted with gpg),
#   BACKUP_CONTAINER (use a plain `docker exec` into this container instead of docker compose; for a single container).
# The database password is not needed: the dump runs inside the PostgreSQL container as its own user.
set -euo pipefail
umask 077
: "${BACKUP_DIR:?BACKUP_DIR is required (an absolute folder outside the project)}"
KEEP="${BACKUP_KEEP_DAYS:-14}"; DB="${DB_NAME:-fdapi}"; USER_NAME="${DB_USER:-fdapi}"; SERVICE="${POSTGRES_SERVICE:-postgres}"
FILES="${COMPOSE_FILES:--f docker-compose.deploy.yml -f docker-compose.production.yml}"
case "$BACKUP_DIR" in /*|[A-Za-z]:*) ;; *) echo "BACKUP_DIR must be an absolute path" >&2; exit 2;; esac
case "$KEEP" in ''|*[!0-9]*) echo "BACKUP_KEEP_DAYS must be a whole number" >&2; exit 2;; esac
[ "$KEEP" -ge 1 ] && [ "$KEEP" -le 365 ] || { echo "BACKUP_KEEP_DAYS must be 1 to 365" >&2; exit 2; }
mkdir -p "$BACKUP_DIR"; chmod 700 "$BACKUP_DIR"
HERE="$(pwd -P)"; THERE="$(cd "$BACKUP_DIR" && pwd -P)"   # the real folders, so a link or another path style cannot hide a folder inside the project
case "$THERE" in "$HERE"|"$HERE"/*) rmdir "$BACKUP_DIR" 2>/dev/null || true; echo "BACKUP_DIR must not be inside the project folder" >&2; exit 2;; esac
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"; OUT="$BACKUP_DIR/fdapi-$STAMP.dump"; TMP="$OUT.partial"
trap 'rm -f "$TMP" "$TMP.counts"' EXIT
if [ -n "${BACKUP_CONTAINER:-}" ]; then run() { docker exec -i "$BACKUP_CONTAINER" "$@"; }; else
  # shellcheck disable=SC2086
  run() { docker compose $FILES exec -T "$SERVICE" "$@"; }; fi
run pg_dump -U "$USER_NAME" -d "$DB" --format=custom --compress=6 --no-owner > "$TMP"
[ -s "$TMP" ] || { echo "The dump is empty; nothing was kept." >&2; exit 1; }
run pg_restore --list < "$TMP" > /dev/null || { echo "The dump cannot be read back; nothing was kept." >&2; exit 1; }
{ for t in tenants employees face_templates; do printf '%s %s\n' "$t" "$(run psql -U "$USER_NAME" -d "$DB" -tAc "select count(*) from $t" | tr -d '\r ')"; done; } > "$TMP.counts"
mv "$TMP" "$OUT"; mv "$TMP.counts" "$OUT.counts"
if [ -n "${BACKUP_PASSPHRASE_FILE:-}" ]; then
  gpg --batch --yes --pinentry-mode loopback --passphrase-file "$BACKUP_PASSPHRASE_FILE" --symmetric --cipher-algo AES256 -o "$OUT.gpg" "$OUT" && rm -f "$OUT"; OUT="$OUT.gpg"
fi
( cd "$BACKUP_DIR" && sha256sum "$(basename "$OUT")" > "$(basename "$OUT").sha256" )
find "$BACKUP_DIR" -maxdepth 1 -name 'fdapi-*' -type f -mtime +"$KEEP" -delete
echo "Backup written: $OUT ($(wc -c < "$OUT") bytes); copies older than $KEEP days were removed."
