# Release R75 - Policy changes in the Audit Log Viewer and four test packs (EPIC-TEN-06, EPIC-LGN-01, EPIC-PLT-04, EPIC-TEN-09)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-TEN06-004 | The Audit Log Viewer shows the policy changes (agreed by the owner on 9 December) | S149 |
| US-LGN01-022, US-LGN01-023 and the packs of EPIC-PLT-04, EPIC-TEN-09 | Test packs | S150 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S149 | The read, its route, the PostgreSQL proof, the Policy changes section | 4 | **Done 2026-12-09** (backend 3709, PostgreSQL 79) |
| S150 | The pack maker, four packs, release close | 4 | **Done 2026-12-09** (Vitest 1307, Playwright 283) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Policy changes in the Audit Log Viewer:** below the check list, a table of who changed which match-strictness or policy value, from what to what, and when, newest first, for the last 12 months. A Viewer and an Administrator read it; platform people are refused; a person whose account is gone shows as such. Route `GET /admin/v1/logs/policy-changes`.
2. **Test packs** (`Docs/releases/R75/test-packs/`): the sign-in security pack, the whole-console pack, the action-log pack and the tenant-users pack. Each lists every test case of the epic found in the code with its kind and files. They are made by `scripts/make_test_pack.py` and name this release's run as the result. They list what the tests carry; they do not replace reading the acceptance criteria.

## Client UAT
`Docs/runbook/RUN-LOCAL.md` step 41.

## Open points
- **Deferred by the owner:** reset to default, a value per group, checks reading the saved values with the 30-second delay.
- **Not built:** the platform-only parameters (owner decisions open); the dashboard integrator routes, the hourly roll-up job and auto-refresh.
- **Not tried on the deployed consoles:** the new section on the Railway console (deploy of this release is a separate step).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3709 passed, 0 skipped, 3 xfailed; Vitest 1307) |
| Regression of this release | Pass (Playwright 283 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the read is tenant-only by row-level security and refuses platform people) |
| PostgreSQL 16 run (PA-01) | Pass (79 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
