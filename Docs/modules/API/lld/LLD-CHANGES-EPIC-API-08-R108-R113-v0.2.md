# LLD change list EPIC-API-08 v0.2 (10 December 2026)

Change request CR-FDAPI-0002. The code headers name `@lld-file` of the epic's v0.2 document; this file is its change list.

### R111 - US-API08-016 Database backup and restore test
Files:
- `scripts/deploy/backup_db.sh`
- `scripts/deploy/restore_test.sh`
- `backend/scripts/test_backup_scripts.py`
- `Docs/runbook/BACKUP-RESTORE.md`

LLD-EPIC-API-08-deployment-and-tenancy-v0.2.md

### R115 - US-API08-017 Setup script: Docker install, swap size and tunnel on request
Files:
- `source-code/scripts/deploy/server_setup.sh`
- `backend/scripts/test_server_setup_script.py`
- `Docs/runbook/SINGLE-SERVER.md`

The setup script from R113 only checked for Docker, made a 2 GB swap file and never touched a tunnel. It now has three opt-in flags: --install-docker (Debian or Ubuntu, root, distribution packages), --swap-gb N (1 to 64) and --tunnel (a Cloudflare tunnel; needs cloudflared installed and a token file; the token is never printed). Without a flag it does exactly what it did before. Every flag shows its step in a dry run and changes nothing there.
