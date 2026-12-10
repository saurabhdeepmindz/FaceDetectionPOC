# Release R82 - Models and Parameters page (EPIC-PLT-05, new)

Version 0.1 - cut 10 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-10)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-PLT05-001 | A platform administrator sees which models run and the default parameters (read-only; a new small story, to be added to the story index on approval) | S163, S164 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S163 | The catalogue, the route, the switch on the admin API | 3 | **Done 2026-12-10** (backend 3739) |
| S164 | The page, the menu item, the close | 3 | **Done 2026-12-10** (Vitest 1332, Playwright 290, PostgreSQL 80) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
- **Page:** *Models and Parameters* in the platform menu (both platform roles; a tenant person gets 403). It shows the running mode (real models or stand-ins), the four models with job, version, licence, source and the start of the SHA-256, and the default parameters in groups: Match, Picture gate, Enrolment quality, Live-person check, Pictures.
- **Read-only:** nothing can be changed; the answer is never cached; values are drawn as text.
- **Single source:** the figures are read from the same settings the device API reads; a test proves the model list equals the manifest of the PC setup and the list used by the image build.
- **Mode:** the admin API reads the switch `PIPELINE_STAND_INS` (set on Railway as a reference to the device API's value, and in the compose file); it does not call the device API.
- **Note shown on the page:** these are the platform defaults; a tenant's saved policy does not yet change the picture gate or the live-person check.

## Client UAT
Sign in as a platform administrator, open **Models and Parameters**, compare with the HLD.

## Open points
- A tenant's saved policy still does not steer the device API (deferred by the owner).
- Showing the live mode read from the device API itself is not built.
- **Owner decisions of 9 December 2026** stand (see R80).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3739 passed, 0 skipped, 3 xfailed; Vitest 1332) |
| Regression of this release | Pass (Playwright 290 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; both platform roles only; no secret, path or key in the answer) |
| PostgreSQL 16 run (PA-01) | Pass (80 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-10) |

Results: `test-results/regression/2026-12-10_release/` and the sprint folders.
