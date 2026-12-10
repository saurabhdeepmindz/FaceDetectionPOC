# Release R101 - Hosting evidence script

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API07-010 | Hosting evidence (TLS, headers, database encryption) and the list of provider papers | S201, S202 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S201 | Script, tests, runbook, first report | 3 | **Done 2026-12-10** (backend 3908) |
| S202 | Gate and close | 2 | **Done 2026-12-10** (Vitest 1345, Playwright 292, PostgreSQL 97) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- `python -m scripts.hosting_evidence https://<address> ...` checks each public address: TLS 1.2 or newer in use, an old TLS 1.1 connection refused, more than 14 days left on the certificate, and the headers `Strict-Transport-Security` and `X-Content-Type-Options`. With `FDAPI_EVIDENCE_DB_URL` set in your own shell it also checks the database connection is encrypted. Exit code 1 on any FAIL. It prints no address of a database, key or password.
- The report ends with a table of what **only the hosting provider can state in writing**: encryption at rest, backup frequency and retention, one dated restore test, region in India for every part, deletion of backups. Each shows NEEDS PROVIDER EVIDENCE.
- **First report, on the Railway demo (console, admin API, device API): all 15 checks PASS** (TLS 1.3, TLS 1.1 refused, certificate 75 days left, both headers) - `hosting-evidence-railway-demo.md`. The database check was not run there (it needs the database address in your shell).
- Runbook: `Docs/runbook/HOSTING-EVIDENCE.md`.

## Limit
The script proves the connection side only. Encryption at rest, backups and region cannot be proven from outside; they stay open until the provider (Railway for the demo, AWS Mumbai for production) gives them in writing. Railway is the demo, not the production hosting.

## Not in this release
- Report jobs, signed links and schedules; the dashboard hourly roll-up (below about 10,000 checks a day it is not needed).

## Open points
- Provider papers; the signed privacy statement; run the script again on AWS Mumbai.
- Switching `TENANT_PURGE_ENABLED` on (R99) is your decision.
- Accuracy and spoof on ABC pictures, load runs, hosting choice (AWS Mumbai).
- **Epics still pending:** `Docs/Pipeline/PIPELINE-STATUS.html`, `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3908 passed, 0 skipped, 3 xfailed; Vitest 1345) |
| Regression of this release | Pass (Playwright 292 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the script prints no secret) |
| PostgreSQL 16 run (PA-01) | Pass (97 passed; no database change in this release) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Notes on the gate: (1) Playwright had 292 passed, the 2 known failures and `console-shell.spec.ts` (sign out with no server), which passed alone (`playwright-console-shell-rerun.txt`, 7 passed). This test has now failed in two full runs under load (R100 rerun, R101) and passes alone; no console code changed. It deserves a look at its 5-second wait (open item, not hidden). (2) The first bandit run found 1 issue (B310, `urlopen` scheme) in the new script; fixed by refusing non-https addresses, bandit now 0 (recorded in `gates.txt`).

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
