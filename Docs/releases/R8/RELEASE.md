# Release R8 - Security foundation (EPIC-SEC-01), part 8

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Planned**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| - | Support work (no story of the epic): see the sprint tasks | - | S15, S16 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S15 | Carry-in from the first build: front-end project, PostgreSQL 16 run, build tools, owner rows | 0 | 6 | Run 6 Dec 2026: 4 of 6 tasks done; Task 3 partly (PostgreSQL chain waits for migration 0002); Task 5 waits for the owner |
| S16 | API documentation (Swagger / OpenAPI) as a static page | 0 | 8 | Built 6 Dec 2026 |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | (blank until the release closes) |
| Regression of this release | 957 passed, 2 expected xfail (owner rows), 0 failed, 0 skipped; Vitest 14 passed; `test-results/regression/2026-12-06_release/` |
| Security (S) cases | 296 passed, 2 expected xfail |
| Open S1 / S2 defects | 0 (open: DEF-SEC-001 and DEF-SEC-002, both S3) |
| Go / no-go | Go for the build. Release decision with the owner: S3 defects DEF-SEC-001/002 wait for the PostgreSQL migration chain (after migration 0002), and two owner rows are not written. |
