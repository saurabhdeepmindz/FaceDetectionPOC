# Release R91 - Erase scope and the metrics route (EPIC-API-07, API-06)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Owner decisions recorded (10 December 2026)
1. The seventh public route `/health/ready`: agreed.
2. The lowest live-person pass mark 0.58: agreed.
3. The device delete door follows the LLD: only a key made for it may erase (TBD-API07-B04). Built as a new key scope `erase`.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API07-001 | The delete door needs the `erase` key scope | S181 |
| US-API06-003, US-API06-004 | `GET /metrics` and the monitoring hook-up | S182 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S181 | Erase scope, documents | 3 | **Done 2026-12-10** (backend 3851) |
| S182 | Metrics figures, route, runbook, close | 5 | **Done 2026-12-10** (Vitest 1337, Playwright 290, PostgreSQL 84) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Erase scope.** `DELETE /v1/faces/{external_user_id}` now needs a key with the scope **Erase people's data** (`erase`). A key with only enrolment or recognition is refused (403). The API Keys page has a new tick box for it, not ticked by default. **Existing keys do not get the scope**: make a new key if a customer program needs to erase. The console door is unchanged (Tenant Administrator).
- **Metrics.** Both services answer `GET /metrics` (Prometheus text): requests by route template, method and status class with their time; checks by kind and outcome; the time of each stage (capture, detect, quality, live, embed, match, total); spoof refusals by code; and the security counters that already existed. Labels are fixed names only; no tenant, key, person or photo is in the text.
- **Closed by default.** `METRICS_ALLOWED_NETWORKS` (the monitoring network) and `METRICS_TOKEN` (a bearer value) open it; with neither set everyone gets 403. The token is compared in constant time. `Docs/runbook/METRICS.md` shows what to set, a scrape job and first alert rules.

## Not in this release, and why
- **The dashboard's hourly roll-up job and latency histogram (EPIC-TEN-01).** I left them out on purpose: the dashboard reads the call log directly and is fast at today's volume; the roll-up only pays off at high volume. The new stage histogram gives operators the latency view. I can build the roll-up when a customer's volume needs it.
- **Reports (EPIC-API-06 slice E).** Not built.
- **A `/metrics` check from the real monitoring system.** Not done; no monitoring system is connected yet. The route is tested in-process and not yet on Railway with a token.
- Items still waiting on you: Resend DNS, ABC photos and answers, AWS Mumbai hosting.

## Open points
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3851 passed, 0 skipped, 3 xfailed; Vitest 1337) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; /metrics closed by default; an enrol-only key cannot erase) |
| PostgreSQL 16 run (PA-01) | Pass (84 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
