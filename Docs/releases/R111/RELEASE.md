# Release R111 - Database backup and restore test

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (10 December 2026)**. Change request: CR-FDAPI-0002 (gap A10, priority P2 of the gap analysis). Built while the owner was away, on the recommendations the owner accepted by default (`Docs/reports/RECOMMENDATIONS-ACCEPTED-BY-DEFAULT-v0.1.md`).

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API08-016 | Database backup and restore test | S221, S222 |

Requirements (FRD v0.10, Suggested until ABC confirms):
- FR-040.4: The operator shall have a database backup that is checked before it is kept, optionally encrypted, kept for a set number of days on the hosting server (in India), and a restore test that proves it can be restored.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S221 | Tests first and the building | 5 | **Done 10 December 2026** |
| S222 | Gate and close | 3 | **Done 10 December 2026** |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What changed
`scripts/deploy/backup_db.sh` makes a checked, optionally encrypted dump with a row-count manifest and removes copies older than the set days; `restore_test.sh` restores it into a throwaway PostgreSQL 16 and compares the counts. The runbook `BACKUP-RESTORE.md` has the rules (India-hosted, outside the project, encryption, deletion when retention ends) and the real restore steps.

- Tests first: refusals (relative folder, folder inside the project, bad days, missing file), private and strict by default, the dump is checked before it is kept, no password in the scripts
- Build `backup_db.sh` (docker compose or one container; custom format; read-back check; counts; checksum; optional gpg; retention)
- Build `restore_test.sh` (checksum, throwaway pgvector container, application roles, counts compared, cleanup)
- Proved for real on a throwaway PostgreSQL 16 with the real migrations: plain and encrypted backups restored with equal counts; a damaged copy refused
- Runbook `Docs/runbook/BACKUP-RESTORE.md`

LLD: `Docs/modules/` (v0.2 change list of EPIC-API-08). Stories and test cases: `Docs/modules/API/stories/STORIES-ADDENDUM-R108-R113-v0.1.md`.

## Recommendations this release is built on (accepted by default)
- R-10 Backups stay on the India-hosted server or volume, 14 days by default, encrypted when they leave the disk; no cloud copy outside India

## Not in this release
- Threshold tuning on ABC's own pictures (A5): there are no ABC pictures yet; the values above are defaults. A first check on four real pictures of the owner is in `Docs/reports/LOCAL-PICTURE-CHECK-2026-12-10.md`.

## Open points
- Not run on a production server (none yet); a backup older than the last enrolments loses those enrolments
- Erased people stay in older backups until they expire: the retention must be written in the signed privacy statement
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3807 passed, 3 xfailed (libs, apps, tests); scripts 229 passed; capture agent 30 passed; structure check passes; the full suites were run once at the end of R113 and the new tests of each release were run when it was built) |
| Regression of this release | Pass (scripts suite: 14 backup tests passed; real backup and restore proved on a throwaway PostgreSQL 16) |
| Security (S) cases | Pass (secrets scan, structure and security suites clean) |
| PostgreSQL 16 run (PA-01) | Last run in R105 (101 passed); no database or migration change in this release |
| Vitest and Playwright | Not re-run (no console change in R108 to R113) |
| Real models and real people | Run only on four pictures of the owner (see above); not on ABC's people or on real attack material |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (10 December 2026) |
