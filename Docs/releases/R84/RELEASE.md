# Release R84 - The saved policy reaches the checks (EPIC-TEN-06, API-01..04)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-TEN06-001, US-TEN06-004 | The checks read the values the Administrator saved (strictness, face size, head angle) | S167 |
| US-TEN06-003 | The gate uses the saved face size and head angle | S167 |
| US-API04-005 | Frame guidance uses the same values | S167 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S167 | Reader, pipelines, inspect-frame | 4 | **Done 2026-12-10** (backend 3751) |
| S168 | Check by hand, Railway, close | 4 | **Done 2026-12-10** (Vitest 1332, Playwright 290, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Match strictness:** the value saved on the page is the threshold of verify and identify (`threshold_used` in the answer). Without a saved value the platform value 0.42 applies.
- **Face size and head angle:** the saved values steer the gate of enrol, verify, identify and liveness, and the limits of inspect-frame. The head angle can tighten the pitch and roll limits but never loosen them.
- **30 seconds:** a saved change is used within 30 seconds (one database read per tenant in that time). If the read fails, the last values (or the defaults) are used and the check goes on.
- **By hand (PC, real models, owner photos):** strictness 0.55 saved: `threshold_used` 0.55; row deleted: 0.42 again after 30 seconds. Face size 300 pixels saved: one photo refused with ROAMING_TOO_FAR.
- **Railway:** the device API is redeployed with the reader.

## Not in this release
- **Live-person pass mark:** it is a platform setting (`single_pass_min`); the value saved on the page is stored and shown but not applied yet (listed in the wiring gaps).
- **Admin console leftovers:** reset to default, a value per group (waits for ABC's Q-004), the integrator routes under `/v1/telemetry`, the hourly roll-up, the offboarding deletion and the remaining test packs are separate items.

## Open points
- **Not measured:** accuracy and spoof detection on ABC pictures.
- **Mail:** not working from Railway; tenants get a one-time link (R80).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3751 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the tenant comes from the key only; a failed read never opens a check) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
