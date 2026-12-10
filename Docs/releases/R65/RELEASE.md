# Release R65 - Device registry, part 1 (EPIC-API-10): devices, pairing code, Devices page

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
The release recommended after R64 (the device registry). It is the first half of EPIC-API-10; the key check on the device API is part 2.

| Story | Title | Sprints |
|---|---|---|
| US-API10-001 | The device types | S129 |
| US-API10-002 | The profile of each type | S129 |
| US-API10-003 | Register, rename, revoke a device; a new pairing code | S129, S130 |
| US-API10-004 | A device pairs once with its code and gets its own key | S129 |
| US-API10-005 | A Viewer reads the devices; every change is audited | S129, S130 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S129 | Table, types, code and key rules, store, services, routes | 7 | **Done 2026-12-09** (backend 3593, PostgreSQL 67) |
| S130 | Devices page, menu, browser tests | 6 | **Done 2026-12-09** (Vitest 1231, Playwright 264) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Devices (Tenant Administrator):** add a device with a name and a type (USB camera on a PC, IP camera, vendor terminal, mobile phone); the console shows a pairing code once (8 characters, shown XXXX-XXXX, valid 15 minutes, single use). Rename a device, ask for a new code while it is not paired, revoke it (a second click confirms). A Viewer sees the list and a read-only note.
2. **Pairing (device):** `POST /admin/v1/devices/pair` with the code (the only route of this release without a session) returns the device key `fdd_<id>.<secret>` once. A wrong, used, expired or revoked code gets the same refusal; ten tries a minute for one place.
3. **What is stored:** only the hash of the code and of the key. A device belongs to one tenant, and one tenant cannot see or change another's devices (row-level security and a 404). Every change is in the audit log (registered, renamed, revoked, paired, new code) with who and when, never with the code or the key.
4. **Limits:** 200 devices a tenant, 30 registrations an hour for a person.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 31.

## Open points
- **Owner decisions to confirm (suggested):** the device types and their profiles, 15 minutes and single use for the code, the limits, the wording `[S]`.
- **Not built (part 2, R66):** the device key is not yet accepted by the device API, so a paired device cannot send photos with it; the device column in the check log; limits per device; last-seen time; the capture agent.
- **Still pending from earlier:** key check and pipelines on real models and ABC photos; the SMTP login to the mail provider is refused with 535 (needs Deepmindz IT); expiry scheduler, direct-change screen and login lock settings are small items.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3593 passed, 0 skipped, 3 xfailed; Vitest 1231) |
| Regression of this release | Pass (Playwright 264 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; another tenant gets 404, a platform person and a Viewer are refused, one code gives one key, expired and revoked codes are refused alike, only hashes are stored, the code is not in the audit log) |
| PostgreSQL 16 run (PA-01) | Pass (67 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
