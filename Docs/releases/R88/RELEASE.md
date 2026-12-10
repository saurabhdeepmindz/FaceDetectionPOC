# Release R88 - Live-person pass mark connected (Option A) and erase a person's data (EPIC-API-07)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-TEN06-001, US-TEN06-004 | The saved live-person pass mark is used by the checks (Option A of the R87 note) | S175 |
| US-API07-001, US-API07-002, US-API07-003, US-API07-004 | Erase a person's face data from the device API and the console; deletion record; audit | S176 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S175 | Pass mark connected, new start value, migration 0033 | 4 | **Done 2026-12-10** |
| S176 | Erase a person (service, table, two doors), documents, close | 6 | **Done 2026-12-10** (backend 3816, Vitest 1332, Playwright 290, PostgreSQL 83) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Pass mark (Option A, your decision of 10 December):** the value a tenant Administrator saves on the page *Match Strictness and Policy* now decides the live-person result. A single photo passes when its score reaches the pass mark; for a burst the pass mark is the limit for the average score. The other burst rules are unchanged. The start value is **0.58** (it was 0.85 on the page but never used), so no tenant sees a change until they move it. A tenant that never saved a value gets 0.58.
- **Lowest allowed pass mark raised from 0.50 to 0.58 (needs your confirmation):** 0.58 is the limit the platform was tested with; a lower value would make a tenant weaker than anything tested. The highest stays 0.95. Migration 0033 moves a saved 0.85 (the old unused start) or anything under 0.58 to 0.58.
- **Erase a person:** `DELETE /v1/faces/{external_user_id}` (API key with scope `enroll`; optional `group_id`) and `DELETE /admin/v1/employees/{id}` (Tenant Administrator). The person and every face version are removed in one step, all or nothing; the reply holds only a `deletion_record_id`; a second call or an unknown person gives 404 (so a tenant cannot learn whether another tenant has that person). A row in `deletion_records` keeps the outside id, who asked, by which door and when - no name, no photo, no face data. The audit log gets an entry with ids only.

## Not in this release, and why
- **The Delete button in the console screens:** the console door exists, the screen button does not (needs a confirmation dialog and its tests).
- **Deletion at offboarding** of a tenant (owner rule: storage deleted, other data stays inactive): the service is ready to be called; not yet connected.
- **Who may use the device door (TBD-API07-B04):** I used the `enroll` scope; the LLD suggests an administrator-scope key. Please decide.
- **Encryption proof, privacy demonstration pack, no-image-stored proof** (US-API07-005 to 013): not built.
- **Hourly roll-up job, latency histogram, test packs:** as in R87.

## Open points
- **To confirm:** the seventh public route `/health/ready` (R86); the raised lowest pass mark 0.58; the scope for the device delete door.
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3816 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the tenant is the key's or the signed-in person's; Viewer and platform person refused; another tenant's person is 404; the record holds no name) |
| PostgreSQL 16 run (PA-01) | Pass (83 passed, incl. the erasure on the real database) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
