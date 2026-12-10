# Release R74 - Recovery notice for a locked account, the plain console address and mail proven (EPIC-LGN-01)

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-09)**.

## Scope
| Story | Title | Sprints |
|---|---|---|
| US-LGN01-017 | A locked administrator is mailed a recovery notice and sees who unlocks the account | S147, S148 |
| US-LGN01-015 | The plain console address opens the sign-in page | S148 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S147 | The notice callback at the lock, the notice mail, the secrets scan skips the git-ignored `.env` | 4 | **Done 2026-12-09** (backend 3699, PostgreSQL 78) |
| S148 | The page `/account-locked`, the 404 fix, mail proven, redeploy, release close | 5 | **Done 2026-12-09** (Vitest 1295, Playwright 282) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Recovery notice:** when an account locks after too many wrong attempts, its owner is mailed a link to `/account-locked?who=<kind>`. The page names who unlocks: a tenant Administrator for a tenant user, a Platform Super Administrator for a tenant Administrator, another Super Administrator for a platform user. The link holds only the kind of account, no name and no token. If the mail cannot go, the lock and the generic sign-in reply are unchanged.
2. **Plain address:** `/` redirects to `/login` (it showed a 404).
3. **Mail:** the Office 365 login now works; a test mail went through the application's own sender. The mail settings are in the deployment's secrets file.
4. **Secrets scan:** it skips the developer's own git-ignored `.env` (owner approved); `.env.example` and every other file are still scanned, and a test checks that `.gitignore` lists `.env`.

## Client UAT
`Docs/runbook/RUN-LOCAL.md` step 40.

## Open points
- **Not built (waiting for the owner's decision):** reset to default, a per-group value and the policy-change section of the Audit Log Viewer (the LLD marks them 'leave out of Phase 1' or 'to confirm').
- **Still open:** the test packs; the invitation mail and the notice have been tested with a stand-in sender and one real test mail, not yet with a real locked account on the deployed console; the hosting decision; the acceptance round.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `EPIC-RELEASE-SPRINT-MAP.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3699 passed, 0 skipped, 3 xfailed; Vitest 1295) |
| Regression of this release | Pass (Playwright 282 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean; the notice link holds no token or name; a failing notice cannot change the lock) |
| PostgreSQL 16 run (PA-01) | Pass (78 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-09) |

Results: `test-results/regression/2026-12-09_release/` and the sprint folders.
