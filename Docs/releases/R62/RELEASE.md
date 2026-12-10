# Release R62 - Admin application, part 33 (EPIC-PLT-05): tenant parameters with approval, back end

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Dates are filled at sprint planning, not guessed. Status: **Closed - Go (2026-12-08)**.

## Scope
Cut on the owner's instruction "go R62 as you recommend". The owner's rule: the Tenant Administrator edits parameters; the Platform administrator approves; every step is audited with who (id), what (old and new value) and when.

| Story | Title | Sprints |
|---|---|---|
| US-PLT05-001, 002 | Catalogue of parameters with default, range and safe direction | S123 |
| US-PLT05-003 to 005 | Ask for a change with a reason, withdraw, see the effective value | S123, S124 |
| US-PLT05-006, 007 | Approve or reject; two decisions at once give one winner | S123, S124 |
| US-PLT05-008, 009 | Audit of every step; history with filters and CSV export | S123, S124 |
| US-PLT05-010, 011 | Direct platform change with a reason; expiry after 14 days | S123, S124 |
| US-PLT05-012 | The effective value is used by the system | S123 |

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S123 | Storage (migration 0027), catalogue, services, audit, effective value | 10 | **Done 2026-12-08** (backend 3575, PostgreSQL 62) |
| S124 | Eight routes and the release gate | 4 | **Done 2026-12-08** (Vitest 1156, Playwright 246) |

Rule: at most 10 tasks a sprint and 2 sprints a release (CD-16).

## What it does
1. **Catalogue:** three parameters a tenant may ask to change: check retention days (92, range 30 to 92), dashboard default days (7, range 1 to 92), export row limit (100000, range 1000 to 100000). Each has a default, a range and a safe direction.
2. **Request and approval:** the Tenant Administrator asks with a reason; one waiting request per parameter; 30 asks an hour a person. A Super Administrator approves or rejects (Support reads only). Two decisions at the same moment give one winner (the other gets 409). A request waiting 14 days expires.
3. **Direct change:** a Super Administrator can set a value for a tenant with a reason; a waiting request for it is closed.
4. **Audit and history:** every step is written with who, old and new value, reason and time. One history route serves the tenant (own rows only) and the platform (all tenants, filter by tenant), with a CSV export that cannot start a formula in a cell (20 exports a minute).
5. **Used by the system:** the dashboard window default and the audit-log export cap now read the effective value for the tenant; nothing set means the default.
6. **Routes (8):** GET `/admin/v1/parameters`; POST `/parameter-requests`; DELETE `/parameter-requests/{id}`; GET `/parameter-history` and `/parameter-history/export`; GET `/platform/parameter-requests`; POST `/platform/parameter-requests/{id}/approve` and `/reject`; PUT `/platform/tenants/{tenant_id}/parameters/{key}`.

## What running the code found
- PostgreSQL refused an insert whose state value was used both as text and in a comparison (ambiguous type); the comparison is now cast. The mock tests could not show this; the PostgreSQL gate did.
- The new library had no layer in the structure rules; it is placed with the tenant-level libraries.

## Client UAT
See `Docs/runbook/RUN-LOCAL.md` step 28 (interface calls only; screens come in R63).

## Open points
- **Held for the owner:** the SEC-01 clean-up (removing `PasswordService.request_reset`, the unused `SignInService` and `UserService.change_role`) would delete their tests, some of them security tests. Say yes to remove them together with their tests, or no to keep them.
- Not built: the three screens (R63), match strictness through approval (R63), a scheduler that runs the 14-day expiry (the service method exists), a "seen" flag on the decision notice (the last decision is shown on the entry).
- **Device API:** key check and pipelines (the real picture models and ABC photos); mail provider settings (the SMTP login is still refused with 535).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 3575 passed, 0 skipped, 3 xfailed; Vitest 1156) |
| Regression of this release | Pass (Playwright 246 passed, 2 known failures of standard-error.spec.ts, 1 skipped) |
| Security (S) cases | Pass (gates clean, npm audit 0; no session 401, wrong role 403, tenant sees only its own rows, the app role cannot write a value, CSV cells are safe) |
| PostgreSQL 16 run (PA-01) | Pass (62 passed incl. the race and the isolation tests) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (2026-12-08) |

Results: `test-results/regression/2026-12-08_release/` and the sprint folders.
