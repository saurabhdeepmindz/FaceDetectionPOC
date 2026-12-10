# Release R73 - Dashboard extra panels, the evaluation command and the start and stop scripts (EPIC-TEN-01, EPIC-TEN-10)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-TEN01-003 | The dashboard shows spoofs by reason, the busiest minute and server errors | S145 |
| US-TEN10-006 | An evaluation run is stored as counts only by the evaluation command | S146 |
| none | Start and stop scripts and the first deployment | S146 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S145 | Three reads, the `extras` answer, the More detail card | 5 | **Done 2026-12-09** (backend 3694, PostgreSQL 78) |
| S146 | Scoring, the run write, the run service with audit, the command, the scripts, release close | 7 | **Done 2026-12-09** (Vitest 1286, Playwright 279) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **More detail card on the tenant Dashboard:** spoof attempts by reason, the busiest minute (IST) with its count of checks, and the number of calls that ended in a server error, for the chosen period and gate. An older server that does not send them shows no card.
2. **Evaluation command** (`scripts/evaluate.py`, guide `Docs/runbook/EVALUATION-COMMAND.md`): reads a CSV of labelled scores (`kind`, `score`), works out FAR, FRR, APCER, BPCER and the two curves and stores one run, numbers only, in one transaction. Two audit entries (start: who, when, data set, model version; end: run id). A digest of the stored run is kept so a change behind the application can be found. The application roles cannot write these tables and no console or API route does.
3. **Start and stop scripts** (`source-code/start-stop-scripts/`, guide `Docs/runbook/START-STOP.md`): init-env, start, stop, status, first-admin, each as `.sh` and `.ps1`.
4. **Deployment:** the admin application was started with these scripts **on this development PC** (Docker, ports 3010 and 8010 because 3000 and 8000 are used by another program here). It is not on a remote server: no server, provider or address has been given (API-08-007).

## Client UAT
`Docs/runbook/RUN-LOCAL.md` steps 38 and 39.

## Open points
- **Not built:** the trial runner that makes the scores file from real photos (waits for the real models and ABC photos); the integrator routes under `/v1/telemetry`; the hourly roll-up job and auto-refresh; a screen to start an evaluation (by design the command is the only writer).
- **Not tested:** the scripts' PowerShell versions were written but not run here (only the Linux version ran, in Git Bash).
- **After the close (9 December):** the mail login now works (Office 365, after the mailbox was set up); a test mail was sent through the application's own sender. The plain console address showed a 404; it now opens the sign-in page (one new Playwright case, `TC-LGN01-015-J40`, passed on its own; the full counts above were taken before it).
- **Still open from earlier:** hosting decision, the acceptance round on a deployed address.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3694 passed, 0 skipped, 3 xfailed; Vitest 1286) |
| Regression of this release | Pass (Playwright 279 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the command reads two columns only, the owner role writes, audit at start and end) |
| PostgreSQL 16 run (PA-01) | Pass (78 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
