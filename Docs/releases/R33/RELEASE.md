# Release R33 - Tenant creation, part 1 (EPIC-PLT-01), the create route and the first administrator's invitation

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
Back end only. S65: the tenant limits (model, repository), the port and the account-side adapter for the first administrator, the short-code-in-use answer, the tenant settings, the repeat-safe call (idempotency guard) and the cases of the create route. S66: the invitation (link service, mail step, resend), the onboarding service (one unit of work: tenant, limits, first administrator, audit entry) and the two routes: create tenant and resend invitation.

| Story | Title | Sprints |
|---|---|---|
| US-PLT01-002 | Platform administrator creates a tenant with limits and a first administrator (v0.1) | S65, S66 |
| US-PLT01-003 | First administrator's invitation is sent and can be sent again (v0.1) | S66 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S65 | PLT01-002 foundations | 10 | **Done 2026-12-07** (backend 2719 passed, 10 skipped waiting for the route) |
| S66 | PLT01-002, PLT01-003 | 10 | **Done 2026-12-07** (backend 2770) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
Not possible in this release: the routes have no screen yet, and the tenant tables need the migration card (see the open points).

## Open points
- The tenant, tenant_limits and display_no migration (card BE-12 of the roadmap, now planned at S111) is needed before these pieces run on PostgreSQL. Recommendation: pull it forward to S67.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2770 passed, 2 skipped, 3 xfailed) |
| Regression of this release | Pass (eight create cases and five invitation cases; frontend results carried over, no frontend change) |
| Security (S) cases | Pass (gates and bandit clean; TC-PLT01-003-S01, S02 and the S05 to S07 cases pass) |
| PostgreSQL 16 run (PA-01) | Pass (23 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
