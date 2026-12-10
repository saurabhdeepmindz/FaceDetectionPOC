# Release R68 - Parameter decision notice and tenant picker (EPIC-PLT-05)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
The open items of EPIC-PLT-05 that need no ABC data. EPIC-LGN-01 story 017 (the recovery notice) was left out on purpose: the page opens only from a mailed link, and mail still cannot be sent. Reset to default on the Policy page was left out too: the story marks it out of scope.

| Story | Title | Sprints |
|---|---|---|
| US-PLT05-009 | The decision notice with a seen flag; the tenant picker on the platform history | S135, S136 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S135 | Migration 0031, unseen decisions, notices in the list, dismiss route | 5 | **Done 2026-12-09** (backend 3614, PostgreSQL 73) |
| S136 | Notice on the Parameters page, tenant picker, browser tests | 5 | **Done 2026-12-09** (Vitest 1267, Playwright 275) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **A notice of the decision:** when a request of a Tenant Administrator is approved, rejected or runs out (14 days), that person sees a notice on Parameters with what was decided, when, by whom and the note. It stays until they press Got it. The notice belongs to the person who asked; a colleague does not see it. A withdrawn request and a direct change by the platform give no notice. Decisions made before this release do not show up as new.
2. **A tenant picker on the platform Parameter History:** the platform chooses a tenant by name instead of typing an id. If the tenant list cannot be read the typed id is offered as before.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 34.

## Open points
- **Owner decisions to confirm (suggested):** the notice goes to the person who asked only; no notice by e-mail; the wording `[S]`.
- **Not built:** the recovery notice (LGN-01-017, needs the mailed link); reset to default on the Policy page (out of scope in the story); the parameters of the backlog that only the platform sets; the capture agent; client certificates and signed requests.
- **Still pending from earlier:** the device API pictures and models are stand-ins until ABC photos and model files arrive; the SMTP login is refused with 535 (needs Deepmindz IT).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3614 passed, 0 skipped, 3 xfailed; Vitest 1267) |
| Regression of this release | Pass (Playwright 275 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; a notice is for the asker only, a Viewer and a platform person are refused on dismiss, another tenant's request is 404, a note is shown as text) |
| PostgreSQL 16 run (PA-01) | Pass (73 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
