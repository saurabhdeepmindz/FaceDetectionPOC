# Release R100 - Proof that tenant isolation holds on every table

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-PLT01-014 | Row-level security is checked on every tenant table | S199, S200 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S199 | Isolation tests on PostgreSQL | 3 | **Done 2026-12-10** (PostgreSQL 97) |
| S200 | Gate and close | 2 | **Done 2026-12-10** (backend 3899, Vitest 1345, Playwright 292) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
This release changes no application code and needs no deployment; it adds a guard to the gate.
- The test reads the database catalog and finds every table with a `tenant_id` column. Each must have row-level security switched on **and forced**, a policy that compares the row's tenant with the tenant of the session, and a policy for the platform role.
- The app role is then tried on each table: with no tenant in the session it sees no rows, and with another tenant in the session it sees none of that tenant's rows (a table the app role may not read at all counts as isolated).
- A table added later without these rules fails the gate, so the isolation cannot be forgotten.
- **One listed exception: `api_keys`.** The device API finds the tenant from the key, so the key row must be read before a tenant is known. The table keeps only the hash of a key; the test checks there is no column that could hold the key itself.

## Limit of this proof
The read checks run on the gate's database, where most tables are empty, so the catalog checks (policy present, forced) carry the guarantee; the data checks are behaviour proof on the rows that exist. Earlier tests (`test_rls_on_postgres.py`, the journey tests) show the policy hiding real rows.

## Not in this release
- Report jobs, signed links and schedules; the dashboard hourly roll-up (below about 10,000 checks a day it is not needed).

## Open points
- Switching `TENANT_PURGE_ENABLED` on (R99) is your decision.
- Accuracy and spoof on ABC pictures, load runs, hosting choice (AWS Mumbai).
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3899 passed, 0 skipped, 3 xfailed; Vitest 1345) |
| Regression of this release | Pass (Playwright 292 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; tenant isolation proven on every tenant table) |
| PostgreSQL 16 run (PA-01) | Pass (97 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Playwright note: the machine was busy, so runs were slow. The first run had 3 extra failures (connection refused to the stand-in API; kept as `playwright-first-run.txt`). The full rerun had 292 passed, the 2 known failures and one more (`console-shell.spec.ts`, sign out with no server), which passed when its file was run alone (`playwright-console-shell-rerun.txt`, 7 passed). This is the same load flake seen in R97; no code of the console changed in this release.

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
