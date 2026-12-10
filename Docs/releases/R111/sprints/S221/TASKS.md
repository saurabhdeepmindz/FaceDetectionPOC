# Tasks R111 / S221

Version 0.1 - cut 10 December 2026. Status: **Done (10 December 2026)**. Cut by the owner's instruction to build the P2 and P3 gaps while away, on the recommendations accepted by default.

- [x] Task 1: Tests first: refusals (relative folder, folder inside the project, bad days, missing file), private and strict by default, the dump is checked before it is kept, no password in the scripts (P1)  [US-API08-016]
  - Completed: 10 December 2026 - built

- [x] Task 2: Build `backup_db.sh` (docker compose or one container; custom format; read-back check; counts; checksum; optional gpg; retention) (P1)  [US-API08-016]
  - Completed: 10 December 2026 - built

- [x] Task 3: Build `restore_test.sh` (checksum, throwaway pgvector container, application roles, counts compared, cleanup) (P1)  [US-API08-016]
  - Completed: 10 December 2026 - built

- [x] Task 4: Proved for real on a throwaway PostgreSQL 16 with the real migrations: plain and encrypted backups restored with equal counts; a damaged copy refused (P1)  [US-API08-016]
  - Completed: 10 December 2026 - built

- [x] Task 5: Runbook `Docs/runbook/BACKUP-RESTORE.md` (P1)  [US-API08-016]
  - Completed: 10 December 2026 - built
