# PRD R111 / S221 - Database backup and restore test

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (10 December 2026)**.

## 1. Overview
5 tasks (limit 10). Story US-API08-016, change request CR-FDAPI-0002, gap A10.

## 2. Goals
`scripts/deploy/backup_db.sh` makes a checked, optionally encrypted dump with a row-count manifest and removes copies older than the set days; `restore_test.sh` restores it into a throwaway PostgreSQL 16 and compares the counts. The runbook `BACKUP-RESTORE.md` has the rules (India-hosted, outside the project, encryption, deletion when retention ends) and the real restore steps.

## 3. Out of scope
Anything that needs ABC's pictures or a real server; console screens.
