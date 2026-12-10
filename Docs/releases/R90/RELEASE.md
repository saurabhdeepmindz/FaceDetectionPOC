# Release R90 - Privacy proofs and the privacy proof pack (EPIC-API-07)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API07-005, 007, 008, 010 | Tests that prove what is stored and what is never stored | S179 |
| US-API07-004 | Offboarding also deletes held photos | S179 |
| US-API07-013 | The privacy proof pack | S180 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S179 | Four proof areas as tests; held photos erased at offboarding | 5 | **Done 2026-12-10** (backend 3836) |
| S180 | Privacy proof pack, close | 3 | **Done 2026-12-10** (Vitest 1337, Playwright 290, PostgreSQL 84) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Tests that keep the promises true.** A source scan fails if any code on the photo path gains a way to write a file; a watch on the temp and working folders runs during device calls; a check of every table fails if a column that could hold an image appears; keys and passwords are proved to be stored as hashes and the second-factor secret as encrypted; no described reply may name a template, vector, image, password or key hash.
- **Found and fixed while proving:** photos of an unfinished bulk upload are kept sealed (encrypted) in the database until each row is processed. Offboarding a tenant now deletes them too.
- **The privacy proof pack:** `Docs/privacy/PRIVACY-PROOF-PACK.md` and `.html`. It lists every table with what it holds about a person, what is never stored, the three ways to erase, the test that proves each claim, the proofs that depend on the hosting, and the known limits. It is made from the code and a test fails if it is out of date.

## What this does not prove (said openly)
- **Encryption at rest, encrypted backups, the TLS version at the edge and who can read the production database** depend on the hosting (AWS Mumbai when chosen). The pack lists them as checks at deployment with the evidence to keep; no test of this code can prove them.
- **A stale held photo** (an upload that never finishes) is not purged by age; erasing one person does not yet remove that person's line in an unfinished bulk upload.
- **The reply proof reads only the fields the API files describe.** Most console replies are not described field by field; the console employee list is checked field by field in its own tests.
- A backup made before an erasure keeps the person until the backup expires.

## Not in this release
- **Signed privacy statement** for the customer (needs your wording and legal review).
- **Scope for the device delete door (TBD-API07-B04):** still `enroll`; please decide.
- **Hourly roll-up job, latency histogram, test packs:** as before.

## Open points
- **To confirm:** the seventh public route `/health/ready`; the lowest pass mark 0.58; the scope for the device delete door.
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3836 passed, 0 skipped, 3 xfailed; Vitest 1337) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the new proof tests are security tests) |
| PostgreSQL 16 run (PA-01) | Pass (84 passed, incl. held photos erased) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
