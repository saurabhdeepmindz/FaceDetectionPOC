# Release R47 - Admin application, part 19 (EPIC-TEN-05): API keys console

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R47 as you recommend". The device side already checked keys; the console to make them was not built. Integrators need keys before anything else.

| Story | Title | Sprints |
|---|---|---|
| US-TEN05-001 | List the keys of the tenant | S93, S94 |
| US-TEN05-002 | Make a key (the whole key shown once) | S93, S94 |
| US-TEN05-003 | Revoke a key | S93, S94 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S93 | Repository list, console service, schema, three routes, composition, migration 0019, journey | 10 | **Done 2026-12-08** (backend 3129, PostgreSQL 37) |
| S94 | Readers, service, hook, page and route, page file, browser tests, gates | 9 | **Done 2026-12-08** (Vitest 756, Playwright 144) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. The tenant Administrator opens **API Keys** in the menu and sees the label, key id, what the key may do (Enrolment, Recognition), state, when it was made and last used.
2. **Make key** takes a label and what the key may do. The page then shows the whole key **once**, with Copy and a warning; after "I have saved it" or a reload it is gone. The server keeps only the key id and a hash.
3. **Revoke** asks first, then ends the key for good. A device node that held it stops accepting it within a minute (cache time).
4. Only a tenant Administrator may do this, only for their own tenant (taken from the session). A viewer or a platform person gets 403; another tenant's key and an unknown key give the same 403.

## What running the code found
- The key console shares one cache with the sign-in side, so a revoke drops the key from the cache the device nodes read; `AuthComposition` got a public `cache` for that.
- The platform pool had only SELECT on `api_keys`; migration 0019 adds INSERT and UPDATE (no DELETE).

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 13: make a key, copy it, close the panel and check it cannot be shown again, then revoke it and check the row reads Revoked.

## Open points
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them; until set, every invite, send again and approval answers 503.
- A requests-a-minute figure per key (TEN05-008) is deferred: there is no such column yet.
- Removal of an account that has signed in, and the action log of platform administrators.
- Inviting a further tenant Administrator from the platform side.
- The tenant state is read from the database on every request of a tenant person; a short cache is possible if load shows the need.
- Clean-up list: `PasswordService.request_reset`, the unused `SignInService`, the unused `UserService.change_role`.
- The limits are stored; reading them into the limiter and the monthly counter is the platform settings release.
- The cache is in memory in one API process; two error shapes; audit written after the commit.
- Wording `[S]` of the new page still goes to ABC for confirmation.
- Next in the suggested order: sites and groups (EPIC-TEN-04). The remaining work is in `Docs/releases/planned/REMAINING-WORK-2026-12-08.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3129 passed, 0 skipped, 3 xfailed; Vitest 756) |
| Regression of this release | Pass (Playwright 144 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; tenant Administrator only, tenant from the session, key shown once, only a hash kept, no key in the audit, same 403 for another tenant's key) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes make, list, revoke) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
