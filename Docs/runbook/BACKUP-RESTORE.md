# Database backup and restore (R111)

Version 0.1 - 10 December 2026. For the person who runs the server. The scripts are `source-code/scripts/deploy/backup_db.sh` and `restore_test.sh`.

## What a backup holds
Everything in the PostgreSQL database: tenants, people, **face templates**, keys (as hashes), the audit chain and the call log. It does not hold photos (they are never stored) or Redis data (challenges and caches are rebuilt). A dump is **personal data**: treat it like the database itself.

## Rules
1. Keep backups on the **same India-hosted server or volume** (owner decision: hosting in India). Do not copy a dump to a laptop, a mail, a ticket or a chat.
2. The folder must be **outside the project** and is made readable by its owner only. The script refuses a folder inside the project.
3. Encrypt when a backup leaves the server's disk (an external volume or a second site): set `BACKUP_PASSPHRASE_FILE` to a file that holds the passphrase (kept apart from the backups, readable by the operator only). Lose the passphrase and the backup cannot be opened.
4. **Delete when the time is up:** `BACKUP_KEEP_DAYS` (default 14, up to 365) removes older copies on every run. A person erased from the system (right to erasure) stays in older backups until they expire: this is the "deletion of backups when retention ends" item of `HOSTING-EVIDENCE.md`; state the retention in the signed privacy statement.

## Make a backup (every day)
From `source-code/`, with the stack running:
```
BACKUP_DIR=/var/backups/fdapi BACKUP_KEEP_DAYS=14 bash scripts/deploy/backup_db.sh
```
It dumps in PostgreSQL's custom format, reads the dump back to check it, writes the number of rows of `tenants`, `employees` and `face_templates` (`.counts`) and a checksum (`.sha256`), and only then keeps the file. A failed or empty dump is never kept. Run it from cron or a systemd timer once a day, and before every upgrade.

Single container instead of docker compose: `BACKUP_CONTAINER=<container> DB_USER=<user>`.

## Prove a backup can be restored (once a month and after any change)
```
BACKUP_FILE=/var/backups/fdapi/fdapi-<stamp>.dump bash scripts/deploy/restore_test.sh
```
It checks the checksum, restores into a **throwaway** PostgreSQL 16 container (removed at the end), and compares the three row counts with the ones written at backup time. Write the date of a passing run in the hosting evidence.

## Restore for real (a lost or damaged database)
1. Stop the APIs: `docker compose ... stop admin-api recognition-api`.
2. Start an empty PostgreSQL with the pgvector extension and create the roles with `scripts/db/init_roles.sql` (the dump has the permissions of `fdapi_app`, `fdapi_platform` and `fdapi_retention` but not the roles).
3. `docker compose ... exec -T postgres pg_restore -U fdapi -d fdapi --no-owner --exit-on-error < fdapi-<stamp>.dump` (decrypt first with `gpg --decrypt` if the file ends in `.gpg`).
4. Run the migrations (`alembic upgrade head`; nothing changes if the dump is current), start the APIs, check `/health/ready`, sign in and open a tenant.
5. Write down when and why in the audit notes. Face templates are only as new as the backup: people enrolled since then must be enrolled again.

## Proved on
10 December 2026, on a throwaway PostgreSQL 16 with pgvector and the real migrations: plain backup restored with all three counts equal; encrypted backup restored; a damaged copy refused by the checksum. Not yet done on the production server (no production server yet).
