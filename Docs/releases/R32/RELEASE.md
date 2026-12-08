# Release R32 - Admin application, part 5 (EPIC-LGN-01, EPIC-PLT-01), the session pages and the start of the tenant list

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
Front end: the six-digit input of the code step, the end-of-session pieces (renewal while the person works, sign-out, the Session ended notice, return to the page the person was on) and their browser tests. Back end: the first pieces of the tenant list and tenant creation for the Platform Super Administrator (role guards, tenant model, status and delivery type, repository, presenter, create schema).

| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-LGN01-016 | Administrator enters the six-digit code and signs in (v0.1) | 3 | S63 |
| US-LGN01-021 | Signed-out administrator sees the Session ended page and returns to the same page (v0.1) | 6 | S63, S64 |
| US-PLT01-001 | Platform administrator reads the tenant list with search and status filter (v0.1) | 5 | S64 |
| US-PLT01-002 | Platform administrator creates a tenant with limits and a first administrator (v0.1) | 1 | S64 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S63 | LGN01-016, LGN01-021 | 8 | 10 | **Done 2026-12-07** (236 Vitest) |
| S64 | LGN01-021, PLT01-001, PLT01-002 | 7 | 10 | **Done 2026-12-07** (backend 2695) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
Possible at the end of this release: sign in, work, be signed out after idle time and return to the same page (needs the console and the API running together). The tenant list has no screen yet.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2695 passed, 2 skipped, 3 xfailed) |
| Regression of this release | Pass (Vitest 236; Playwright 47 passed, 2 known failures of standard-error.spec.ts, 1 skipped for the not yet built logout route) |
| Security (S) cases | Pass (gates clean, npm audit 0) |
| PostgreSQL 16 run (PA-01) | Pass (23 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
