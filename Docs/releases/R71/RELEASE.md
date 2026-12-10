# Release R71 - Remove a tenant Administrator and the keep date of an offboarded tenant (EPIC-PLT-04, EPIC-PLT-01)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**. Built on the recommended defaults; the decisions below are suggested and wait for the owner.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-PLT04-017 | A Super Administrator removes a tenant Administrator; the last one of a tenant is kept | S141, S142 |
| US-PLT01-014 | An offboarded tenant carries the day its usage records are kept until (12 months) | S141, S142 |

The action-log screen named in the plan was **already built** (`/platform/action-log`); the pending list was out of date and is corrected.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S141 | Removal of a tenant Administrator, keep date written at offboarding | 4 | **Done 2026-12-09** (backend 3647, PostgreSQL 76) |
| S142 | Remove button and refusal in words, keep date on the tenant page, browser test, close | 5 | **Done 2026-12-09** (Vitest 1271, Playwright 276) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Remove a tenant Administrator:** on Platform Administrator Users a Super Administrator sees Remove on the tenant Administrators too. After the question the person can no longer sign in, their sessions end, the account is kept so the audit trail still names them. The **last active Administrator of a tenant cannot be removed** (409, the page says to invite another first); two removals at the same moment leave one (proved on PostgreSQL). Support, a Viewer and another tenant Administrator are refused. A Viewer is still removed by the tenant Administrator.
2. **Keep date:** offboarding a tenant writes the time and the day the usage records are kept until (12 months later) in one write with the status change; the tenant page shows it. The two columns existed but were never filled. **Only the date is recorded; the deletion of the data waits for the privacy epic** (EPIC-API-07).

## Client UAT
`Docs/runbook/RUN-LOCAL.md` step 36.

## Open points
- **Owner decisions to confirm (suggested):** only a Super Administrator removes a tenant Administrator; a tenant never ends with no Administrator; the keep period is 12 months (TBD-PLT01-01); the wording `[S]`.
- **Not built:** the deletion after the keep date; the separation pack (PLT-01-014 test pack); a tenant-side way to remove its own Administrator.
- **Still open from earlier:** mail (SMTP 535), hosting decision, the acceptance round on the deployed address.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3647 passed, 0 skipped, 3 xfailed; Vitest 1271) |
| Regression of this release | Pass (Playwright 276 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; only a Super Administrator may remove, Support, Viewer and a tenant Administrator refused, the last Administrator of a tenant kept, sessions end, removed account hidden from every read) |
| PostgreSQL 16 run (PA-01) | Pass (76 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
