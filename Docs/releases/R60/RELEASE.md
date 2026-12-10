# Release R60 - Admin application, part 31 (EPIC-TEN-10): Accuracy and Speed Dashboard

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R60 as you recommend". Only EPIC-TEN-10 is built; the decision parameters (EPIC-PLT-05) have no stories and need the owner first.

| Story | Title | Sprints |
|---|---|---|
| US-TEN10-001 | Parameter table with the status set on the server | S119, S120 |
| US-TEN10-002 | Live speed figures: response time, p95, throughput, server errors | S119, S120 |
| US-TEN10-003 | Evaluation runs, curves and the age of the latest run | S119, S120 |
| US-TEN10-004 | Speed by step | S119, S120 |
| US-TEN10-007 | Evaluation figures are read-only to the application | S119 |
| US-TEN10-009 to 011 | The page, the threshold curve and spoof-check errors, speed by step | S120 |
| US-TEN10-012 | Export CSV of each panel | S119, S120 |
| US-TEN10-013 | The empty state and the older-than-90-days banner | S120 |
| US-TEN10-014 | Viewer read-only line, ended session, failed read | S120 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S119 | Migration 0026, read repository, target policy, service, CSV export, four routes, PostgreSQL tests | 9 | **Done 2026-12-08** (backend 3535, PostgreSQL 58) |
| S120 | Readers, service, hook, page, chart, route, browser and look tests | 9 | **Done 2026-12-08** (Vitest 1155, Playwright 246) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Parameters against targets:** a table of eight parameters (FAR, FRR, APCER, BPCER, response time average and p95, throughput, server errors) with the value, the target and a status. The status is decided on the server and shown as a word and a shape, never colour alone.
2. **Curves:** the threshold curve (FAR and FRR against the threshold, the chosen threshold marked in words) and the spoof-check errors (APCER and BPCER against the live-person score), from the latest evaluation run.
3. **Speed by step:** the average time of each step of a check, with the total, from the last 7 days.
4. **Each panel** has a Graph and Table switch and its own Export CSV; every export is recorded and limited to 20 a minute per person.
5. **States:** no evaluation run yet (the live speed still shows), a run older than 90 days (banner with its date), a failed read with Try again, an ended session, and the read-only line for a Viewer.
6. **Safety:** the evaluation tables can only be read by the application; a tenant sees only its own runs; the page changes nothing.

## What running the code found
- A float error made 0.1 x 0.8 equal 0.08000000000000002, so a value of exactly 0.08% was wrongly "close to the limit"; the limit is now rounded.
- The p95 of 212 ms in the mock-up is marked Met there, but under the written 80% rule it is Close to the limit (see the decisions below).

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 26.

## Open points
- **Owner decisions to confirm (suggested):** the targets (FR-043 table: FAR below 0.1%, FRR below 3%, APCER below 1%, BPCER below 3%, 250 ms, 15 to 25 checks a second, errors below 0.1%); the **status rule** (close to the limit from 80% of the limit, so p95 212 ms is Close to the limit although the mock-up says Met; say if the mock-up is right and the rule should change); throughput as a range; live figures for the last 7 days with no period or gate filter; errors % taken from the live log, else from the load run; the steps panel shows only the stages recorded today (capture and total); a run before a model change is not marked.
- **No evaluation command yet (US-TEN10-006):** until it exists a run can only be written with the owner database role, so the page shows "No evaluation run yet" for the accuracy figures. The key-based routes for the integrator (US-TEN10-005) are not built.
- **EPIC-PLT-05 (decision parameters)** stays open: please say which parameters a tenant may change and who approves.
- **Device API:** key check and pipelines (the real picture models and ABC photos); mail provider settings (the SMTP login is still refused with 535).
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- Wording `[S]` goes to ABC for confirmation.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3535 passed, 0 skipped, 3 xfailed; Vitest 1155) |
| Regression of this release | Pass (Playwright 246 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; only a tenant Administrator or Viewer reads, no session 401, a Support or platform person refused, statuses and targets set only on the server, evaluation tables read-only to the application, tenant isolation proved on PostgreSQL) |
| PostgreSQL 16 run (PA-01) | Pass (58 passed, includes tenant isolation of runs and curves and the read-only proof) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
