# Release R13 - Security foundation (EPIC-SEC-01), part 13

Version 0.2 - re-cut 6 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Built** (7 December 2026); release gate: **Go**.

## Scope
| Story | Title | Cards | Sprints |
|---|---|---|---|
| US-SEC01-005 | Input handling: every field is checked by a request schema - v0.1 | 2 | S25 |
| US-SEC01-006 | Input handling: hostile text, line breaks and operating-system commands - v0.1 | 1 | S25 |
| US-SEC01-010 | Input handling: repeat has no second effect; failed multi-step actions are undone - v0.1 | 2 | S25, S26 |
| US-SEC01-011 | Input handling: size, page and rate limits - v0.1 | 1 | S25 |
| US-SEC01-013 | Session and credentials: secrets stored as salted hashes and tokens from a secure random source - v0.1 | 2 | S26 |
| US-SEC01-014 | Session and credentials: lock-out, password rules and password list - v0.1 | 4 | S25, S26 |
| US-SEC01-015 | Session and credentials: session life, refresh rotation and cookies - v0.1 | 1 | S25 |
| US-SEC01-016 | Session and credentials: sign-in rate limit with one message, and second factor - v0.1 | 1 | S26 |

## Sprints
| Sprint | Content | Cards | Tasks | Status |
|---|---|---|---|---|
| S25 | EPIC-SEC-01 security baseline: stories 005, 006, 010, 011, 014, 015 | 8 | 10 | Built (7 Dec 2026) |
| S26 | EPIC-SEC-01 security baseline: stories 010, 013, 014, 016 | 6 | 10 | Built (7 Dec 2026) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
None: this release is platform security work with no screen. The owner decides when the first client UAT week is held (after the first release that has a screen).

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | 1804 passed, 0 skipped, 3 expected xfail (two owner rows and TC-SEC01-005-S02), 0 failed (R1 to R12 are inside this run) |
| Regression of this release | 64 new back-end tests in S25 and 64 in S26; Vitest 120 passed (+32); Playwright 13 passed and 3 failed (`standard-error.spec.ts`, needs a running console; failing since S24, listed in the S25 and S26 summaries); `test-results/regression/2026-12-07_release/` |
| Security (S) cases | tests/security folder: 357 passed, 0 skipped, 3 expected xfail; the three skips of R12 and S25 are now real tests |
| PostgreSQL 16 run (PA-01) | Migrations 0000 to 0004 up, down, up on PostgreSQL 16 (pgvector image); 8 RLS and audit-guard tests pass; the platform role sees the platform user, the app role sees none without a tenant. DEF-SEC-001 and DEF-SEC-002 Fixed. `test-results/postgres/`, script `source-code/scripts/db/run_pg_gate.sh` |
| Open S1 / S2 defects | 0 |
| Go / no-go | Go for the build, which closes the security foundation (EPIC-SEC-01). Open: TC-SEC01-005-S02 waits for the list routes (list epics, not scheduled); DEF-SEC-005 (closed 7 Dec 2026 in R14), two owner rows (incident walk-through, threat-note review), the choice of ESLint or the lint script, and the 3 Playwright contract tests that need a running console. |
| Defect reports | `reports/defects/DEFECT-TREND-R13` and `reports/security/SECURITY-DEFECT-REPORT-R13`: 6 defects in 13 releases, 1 open (DEF-SEC-005, S3), none S1 or S2; tenant isolation (A01) is the class that recurs |
