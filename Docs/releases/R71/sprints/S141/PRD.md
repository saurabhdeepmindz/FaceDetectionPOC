# PRD R71 / S141 - Remove a tenant Administrator; keep date

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
3 tasks of work and the gates (limit 10). Stories: US-PLT04-017, US-PLT01-014.

## 2. Goals
A platform operator can take access away from a tenant Administrator without orphaning the tenant, and an offboarded tenant carries its keep date.

## 3. Decisions applied (recommended, to confirm)
- Only a Super Administrator removes a tenant Administrator; the account is kept for the audit trail and its sessions end.
- The last active Administrator of a tenant cannot be removed (409); invite another first.
- A Viewer is still removed by the tenant Administrator.
- Keep period: 12 months after offboarding (TBD-PLT01-01). Only the date is written; the deletion itself waits for the privacy epic (EPIC-API-07).

## 4. Out of scope
A tenant-side removal screen of a tenant Administrator; the deletion job.

## 5. Tests carried forward
All tests of S01 to S140.
