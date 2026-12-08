# Release R34 - Admin application, part 6 (EPIC-PLT-01), the Create Tenant screen and the result page

Version 0.1 - cut 7 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-07)**.

## Scope
Front end: the tenant types and service (list, create, resend), the form check (`tenantSchema`), the shared Select, the Create Tenant page, its route and page file, the result page with the "not sent" state and Send again, and their browser tests (PLT-05). The back end of create and resend was built in R33.

| Story | Title | Sprints |
|---|---|---|
| US-PLT01-007 | Platform user reads the tenant list (types and service only) | S67 |
| US-PLT01-010 | Platform administrator fills in the Create Tenant form | S67, S68 |
| US-PLT01-011 | Result page, "not sent" state and Send again | S68 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S67 | PLT01-007, PLT01-010 | 9 | **Done 2026-12-07** (Vitest 274) |
| S68 | PLT01-010, PLT01-011 | 10 | **Done 2026-12-07** (Vitest 290, Playwright 59) |

Rule: at most 10 tasks a sprint and 2 sprints a release (changed only when the owner says so).

## Client UAT
Possible at the end of this release only with the console and the admin API running together and the create route attached to the app (see the open points of R33).

## Open points
- Raised while building: the sign-in code step did not keep the role in the screen state (fixed in S68, `useCodeSignIn`); a reload empties the role (decision G2 in `ToDo/DECISIONS-PENDING.md`); the short code length question is G1.
- No console shell or tenant list page exists yet: Cancel and Back go to `/platform/tenants`, and the HF `Review limits` button waits for PLT-06.
- The tenant migration is still planned at S111; the create route cannot save on PostgreSQL before it.
- The high-fidelity page says the short code is "letters and digits, up to 8"; the server accepts 2 to 12. The form follows the server (12) and shows that text; the owner should confirm 8 or 12.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 2770 passed, 2 skipped, 3 xfailed; Vitest 290) |
| Regression of this release | Pass (Playwright 59 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; TC-PLT01-010-S01, S02 pass) |
| PostgreSQL 16 run (PA-01) | Pass (23 passed) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-07) |
