# Release R44 - Admin application, part 16 (EPIC-LGN-01, EPIC-PLT-01): A closed tenant cannot sign in, Disable and Enable

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R44 as you recommend". After R43 a suspend ended the open sessions of a tenant's accounts, but the same people could sign in again at once. This release makes the console refuse sign-in (both steps) and every request for a suspended or offboarded tenant, and adds Disable and Enable to the user lists.

| Story | Title | Sprints |
|---|---|---|
| US-LGN01-001, US-LGN01-002, US-SEC01-001 | Sign-in and every request refuse a person of a closed tenant or a disabled account | S87 |
| US-PLT01-004 | A suspended tenant stays closed for its own people until it is active again | S87 |
| US-LGN01-003 | An administrator disables and enables an account | S87, S88 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S87 | Refusal at sign-in step one and two and at every request, wiring, disable and enable service and routes, whole-stack journey | 10 | **Done 2026-12-08** (backend 3103, PostgreSQL 37) |
| S88 | Service, hook, page and route for Disable and Enable, browser and look-and-layout tests, gates | 9 | **Done 2026-12-08** (Vitest 650, Playwright 133) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **A closed tenant stays closed.** A person of a suspended or offboarded tenant gets the same refusal as a locked account, at the password step, at the code step and on every later request. The body says nothing about the reason; the audit records `tenant_closed`. A wrong password still looks like any wrong password, so nobody without the password learns the state of a tenant. Platform people are not tied to a tenant and are not affected.
2. **Disable and Enable.** The user lists show a Disable button for a person and Enable for a disabled one (rule L-D3, as for Unlock). Disable ends the person's open sessions at once and the state column shows Disabled; Enable gives back Active (or Invited when the person never set a password) with a clean failure count. Repeating either changes nothing and is audited once. A refused attempt is audited.
3. A disabled account is refused at both sign-in steps the same way.

## What running the code found
- The console signs in through `LoginFlowService` and `CodeStepService`; the older `SignInService` is not used by any route, so the check went on the two in use.
- The PostgreSQL journey proves: while suspended the tenant administrator is refused; after the reactivation they sign in; Disable ends that session and Enable does not bring it back.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` steps 8 to 10: suspend a tenant, try to sign in as its administrator (refused), reactivate and sign in; as the tenant's Administrator disable a viewer, see the viewer's session end and the state read Disabled; enable the viewer again.

## Open points
- Mail provider settings (`SMTP_*`, `CONSOLE_BASE_URL`): Deepmindz IT will supply them; until set, an approval answers 503.
- Invite a new account and change a role (the rest of the user pages): proposed as the next release.
- The tenant state is read from the database on every request of a tenant person; a short cache is possible if load shows the need.
- The limits are stored; reading them into the key limiter and the monthly counter is the platform settings release.
- `PasswordService.request_reset` (earlier sprint) issues a link with no approver; nothing calls it; remove it in a clean-up. The older `SignInService` is also unused and can go in the same clean-up.
- The cache is in memory in one API process; a Redis-backed store is for the deployment release.
- Two error shapes (`code` at the top level on login, code, refresh; `error.code` on the credential and tenant routes).
- Audit entries are written after the commit (a failure there is logged, the action stands).
- Wording `[S]` of the new buttons still goes to ABC for confirmation.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3103 passed, 0 skipped, 3 xfailed; Vitest 650) |
| Regression of this release | Pass (Playwright 133 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; the refusal gives no reason and only after a right password, unknown tenant counts as closed, disable and enable cut by rule L-D3 with refusals audited, a disabled person's sessions end) |
| PostgreSQL 16 run (PA-01) | Pass (37 passed, includes the refused sign-in of a suspended tenant, Disable and Enable) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
