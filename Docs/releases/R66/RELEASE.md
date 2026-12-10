# Release R66 - Device registry, part 2 (EPIC-API-10): the device key on the device API, last seen, the device in the check log

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
The release recommended after R65. It finishes the main line of EPIC-API-10: a paired device now works on the device API.

| Story | Title | Sprints |
|---|---|---|
| US-API10-006 | The paired device key is accepted by the device API; last seen | S131, S132 |
| US-API10-007 | The check log names the device; revoking stops the key at once | S131, S132 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S131 | Migration 0029, key lookup chain, guard wiring, revoke, check log read | 7 | **Done 2026-12-09** (backend 3597, PostgreSQL 69) |
| S132 | Last seen column, device name in the Audit Log Viewer, browser test | 5 | **Done 2026-12-09** (Vitest 1234, Playwright 265) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **A paired device works on the device API:** it sends its key `fdd_<id>.<secret>` in the header `X-API-Key`, like an API key. The device API tells the two kinds apart by the start of the id. A wrong secret, an unknown id, a device still waiting for its code and a revoked device all get the same refusal as a wrong API key.
2. **What a device may do:** recognise only (verify, identify, liveness, challenge, inspect). Enrolling needs an API key or the console.
3. **Last seen:** every key check that reaches the database marks the device seen (at most about once a minute for a key). The Devices page has a Last seen column (IST, or a dash).
4. **The check log names the device:** the Audit Log Viewer shows the device name in brackets beside the key for a call made with a device key. A call made with an API key looks as before. The name is read in the tenant's own session, so another tenant's device cannot appear.
5. **Revoking stops the key at once:** the cached key is removed in the same step; the audit entry records whether that worked (`key_forgotten`). If the cache cannot be reached the key ends within a minute.
6. **Limits per device:** the request limit already counts every key on its own, so each device has its own bucket. A limit value set per device in the console is not built.
7. **How the tenant is found:** the device API does not know the tenant before it has read the key. Two narrow database policies let the application role see and mark seen only the one device whose key id the server declared for that transaction; with nothing declared it sees no device.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 32.

## Open points
- **Owner decisions to confirm (suggested):** a device may recognise only; the `fdd_` key id; a limit per device taken from the existing per-key limit; the wording `[S]`.
- **Not built:** a limit value set per device; the capture agent; client certificates and signed requests; the device in the CSV export; a filter by device in the Audit Log Viewer.
- **Still pending from earlier:** the pictures and models of the device API are stand-ins until ABC photos and model files arrive; the SMTP login to the mail provider is refused with 535 (needs Deepmindz IT); the expiry scheduler, the direct-change screen and the login lock settings are small items.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3597 passed, 0 skipped, 3 xfailed; Vitest 1234) |
| Regression of this release | Pass (Playwright 265 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; wrong, unknown, waiting and revoked keys get one refusal, a device may not enrol, the application role sees no device unless one key id is declared, revoke forgets the cached key, a device name is shown as text) |
| PostgreSQL 16 run (PA-01) | Pass (69 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
