# Release R89 - Console Delete button and face data erased at offboarding (EPIC-API-07, PLT-01)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API07-004, US-PLT01-004 | At offboarding the face data of the tenant is deleted | S177 |
| US-API07-002 | The Delete button on the Employee List | S178 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S177 | Offboarding erases the face data | 2 | **Done 2026-12-10** (backend 3819) |
| S178 | Delete button, close | 3 | **Done 2026-12-10** (Vitest 1337, Playwright 290, PostgreSQL 84) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Offboarding:** when the platform owner offboards a tenant (after typing its short code and a written reason), every face version of the tenant is deleted in the same step as the status change; if the deletion fails the status does not change. The people stay on file as **inactive** for the record (owner rule: storage is deleted, other data stays inactive). The audit entry says how many face rows were deleted. Suspending a tenant deletes nothing.
- **Delete button:** on the Employee List a Tenant Administrator sees **Delete data** on each row. It asks "Delete this person and all of their face data for good? This cannot be undone." and only the answer **Yes, delete for good** sends the request (`DELETE /admin/v1/employees/{id}`, built in R88). The row then shows that the person is gone and a record was kept. A Viewer sees no button; the server refuses a Viewer anyway.

## Not in this release, and why
- **Encryption proof, no-image-stored proof, privacy demonstration pack** (US-API07-005 to 013): not built.
- **Deleting the other records of an offboarded tenant** (users, usage, audit): by the owner's rule they stay inactive for the record until the keep period ends; the purge after that period is not built.
- **Scope for the device delete door (TBD-API07-B04):** still `enroll`; please decide.
- **Hourly roll-up job, latency histogram, test packs:** as before.

## Open points
- **To confirm:** the seventh public route `/health/ready`; the lowest pass mark 0.58; the scope for the device delete door.
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3819 passed, 0 skipped, 3 xfailed; Vitest 1337) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; a Viewer is refused; offboarding deletes only the offboarded tenant's rows; a wrong confirmation deletes nothing) |
| PostgreSQL 16 run (PA-01) | Pass (84 passed, incl. the tenant-wide erase on the real database) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
