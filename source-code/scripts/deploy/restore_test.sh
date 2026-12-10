#!/usr/bin/env bash
# Restore test (R111): proves a backup can be restored, in a throwaway container that is removed at the end. Run after each backup change and at least once a month; write the date in the hosting evidence.
# Usage:  BACKUP_FILE=/path/fdapi-<stamp>.dump bash scripts/deploy/restore_test.sh      (BACKUP_PASSPHRASE_FILE too, for a .gpg file)
# It restores into an empty database and compares the row counts of tenants, employees and face_templates with the `.counts` file written at backup time. Needs Docker. Touches nothing else.
set -euo pipefail
umask 077
: "${BACKUP_FILE:?BACKUP_FILE is required}"
[ -f "$BACKUP_FILE" ] || { echo "Backup file not found" >&2; exit 2; }
[ -f "$BACKUP_FILE.sha256" ] || [ -f "${BACKUP_FILE%.gpg}.sha256" ] || echo "Note: no checksum file beside the backup" >&2
if [ -f "$BACKUP_FILE.sha256" ]; then ( cd "$(dirname "$BACKUP_FILE")" && sha256sum -c "$(basename "$BACKUP_FILE").sha256" >/dev/null ) || { echo "The checksum does not match: the backup is damaged" >&2; exit 1; }; fi
WORK="$(mktemp -d)"; NAME="fdapi-restore-test-$$"
trap 'docker rm -f "$NAME" >/dev/null 2>&1 || true; rm -rf "$WORK"' EXIT
DUMP="$BACKUP_FILE"
case "$BACKUP_FILE" in *.gpg)
  : "${BACKUP_PASSPHRASE_FILE:?BACKUP_PASSPHRASE_FILE is required for an encrypted backup}"
  DUMP="$WORK/restore.dump"; gpg --batch --yes --pinentry-mode loopback --passphrase-file "$BACKUP_PASSPHRASE_FILE" -o "$DUMP" --decrypt "$BACKUP_FILE";; esac
PW="$(python -c "import secrets;print(secrets.token_hex(12))" 2>/dev/null || date +%s%N)"
docker run -d --name "$NAME" -e POSTGRES_PASSWORD="$PW" -e POSTGRES_DB=restore pgvector/pgvector:pg16 >/dev/null
for _ in $(seq 1 40); do docker exec "$NAME" pg_isready -U postgres -d restore >/dev/null 2>&1 && break; sleep 2; done
docker exec "$NAME" psql -U postgres -d restore -qc "create extension if not exists vector" >/dev/null
# The dump holds the permissions of the three application roles but not the roles (roles belong to the server). A new server needs them first: scripts/db/init_roles.sql makes them.
for role in fdapi_app fdapi_platform fdapi_retention; do docker exec "$NAME" psql -U postgres -d restore -qc "create role $role nologin" >/dev/null; done
docker exec -i "$NAME" pg_restore -U postgres -d restore --no-owner --exit-on-error < "$DUMP"
COUNTS="${BACKUP_FILE%.gpg}.counts"; STATUS=0
while read -r table expected; do
  got="$(docker exec "$NAME" psql -U postgres -d restore -tAc "select count(*) from $table" | tr -d '\r ')"
  if [ "$got" = "$expected" ]; then echo "ok   $table: $got rows"; else echo "FAIL $table: restored $got, backup said $expected" >&2; STATUS=1; fi
done < "$COUNTS"
[ "$STATUS" = 0 ] && echo "Restore test passed on $(date -u +%Y-%m-%d)." || echo "Restore test FAILED." >&2
exit "$STATUS"
