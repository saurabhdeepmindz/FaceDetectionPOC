# Release R94 - Rate-limit headers on error replies and the mail log line

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-API05-001 | Rate-limit headers on every authenticated reply, errors included | S187 |
| US-PLT01-003 | The invitation mail leaves a log line | S187 |
| US-API05-015 | The conformance pack run with a real tenant key | S188 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S187 | Headers on errors, mail log line | 3 | **Done 2026-12-10** (backend 3877) |
| S188 | Deploy, conformance run, close | 3 | **Done 2026-12-10** (Vitest 1337, Playwright 290, PostgreSQL 84) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Defect found and fixed.** The conformance pack, run on the Railway test service with a real tenant key (Recognition only), showed that an authenticated reply that is an error (for example a 400 for an unreadable image) left out `X-RateLimit-Limit` and `X-RateLimit-Remaining`. The design says every answer carries them. A small middleware now puts them back on such replies; a good reply is not changed and has each header once; a reply with no key has none. After the fix the pack gives **11 of 12**; the 12th is the open documentation page, which the test service keeps open on purpose (the production service must pass it).
- **Mail log line.** A sent invitation writes "invitation mail sent (try n of m)"; a failure writes the number of tries and the kind of problem (for example a timeout). No address, link or password is ever in the line.
- **Mail on Railway works.** With the Office 365 settings on the admin-api service, an invitation mail reached the tenant's inbox and the tenant signed in with the authenticator (owner's check, 10 December). The earlier block on port 587 did not happen.

## Open points
- The tenant key used for the run was pasted in a chat; **delete it on the API Keys page** (it had the Recognition scope only).
- Accuracy and spoof on ABC pictures, load runs, hosting choice (AWS Mumbai).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3877 passed, 0 skipped, 3 xfailed; Vitest 1337) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; no secret in the log lines; no header on a reply with no key) |
| PostgreSQL 16 run (PA-01) | Pass (84 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
