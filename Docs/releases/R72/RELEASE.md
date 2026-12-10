# Release R72 - Keep period per tenant and the capture agent for a USB camera (EPIC-PLT-01, EPIC-API-10)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Owner decisions applied (9 December 2026)
- Only a Super Administrator removes a tenant Administrator; the removal is a soft delete (the account is kept, inactive).
- A tenant always has at least one Administrator.
- The keep period is 12 months and **configurable per tenant** (built in this release).
- The capture agent is a **small Python program** (built in this release).
- The owner also stated the offboarding rule: **the storage (photos, face data) is deleted, all other data stays inactive for the record**, so the customer can come back. That deletion is not built yet: it belongs to the privacy epic (EPIC-API-07) and is listed as pending.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-PLT01-014 | The keep period of an offboarded tenant's usage records is set per tenant | S143, S144 |
| US-API10-006 | A capture agent for a USB camera: pair once, then challenge, burst, identify | S144 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S143 | Migration 0032, the per-tenant keep period (route, audit, offboarding, moving date), PostgreSQL proof | 5 | **Done 2026-12-09** (backend 3671, PostgreSQL 77) |
| S144 | Keep card on the tenant page, the capture agent with its tests and contract test, the guide, release close | 6 | **Done 2026-12-09** (Vitest 1282, Playwright 278) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Keep period per tenant:** each tenant has a number of months (1 to 120, default 12). A Super Administrator changes it on the tenant page (**Keep period** card); Support sees it without a button. Offboarding writes the keep date from the tenant's own value; changing the period of an offboarded tenant moves the date. Each change is audited. The deletion itself is not built (see above).
2. **Capture agent** (`source-code/capture-agent/`, guide `Docs/runbook/CAPTURE-AGENT.md`): `fdapi-agent pair` exchanges the console's one-time pairing code for the device key and keeps it in the operating system credential store (or a private file if `keyring` is not installed); `fdapi-agent check` and `watch` ask for a fresh challenge, take 3 photos, call identify and print the result in words. It never prints the key, accepts only https addresses (plain http only for localhost), and shows a result it cannot read as "not recognised".
3. **Contract proof:** a test of the server checks that the agent's request is accepted by the real identify schema and that the agent reads real answers of the identify presenter.

## Client UAT
`Docs/runbook/RUN-LOCAL.md` step 37 and `Docs/runbook/CAPTURE-AGENT.md`.

## Open points
- **Not built:** the deletion of storage at offboarding (EPIC-API-07); a live preview and a door signal in the agent; client certificate and signed request.
- **Not run here:** the agent against a real USB camera and the live device API (this PC has neither the models nor a camera set up for it); the tests use a fake camera and a fake server, and the contract test uses the real schemas. The first real run is the owner's gate PC.
- **Wording `[S]`** on the Keep period card is suggested for ABC to confirm.
- **Still open from earlier:** mail (SMTP 535), hosting decision, the acceptance round on the deployed address.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3671 passed incl. the agent tests, 0 skipped, 3 xfailed; Vitest 1282) |
| Regression of this release | Pass (Playwright 278 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean incl. the agent folder, npm audit 0; only a Super Administrator may set the period, the range is checked on the server, the agent refuses other URL schemes and never prints the key) |
| PostgreSQL 16 run (PA-01) | Pass (77 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
