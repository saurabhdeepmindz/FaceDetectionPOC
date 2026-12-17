# Release R129 - Tenant state change: clearer short-code check, a longer reason with a character counter

Version 0.1 - cut 17 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (17 December 2026)**. Change request: CR-FDAPI-0002 addendum. Found when the owner tried to offboard the test tenant on Railway: the red "Offboard this tenant" button stayed disabled and nothing was sent, because the owner typed the tenant number (TEN-006) and the page needs the short code (kesri); nothing on the page said so. The owner also asked for a longer reason field with the characters left shown.

## Scope
| Story | Title | Epic | Sprint |
|---|---|---|---|
| US-PLT01-004, US-PLT01-009 | State change of a tenant (suspend, reactivate, offboard): confirmation help and the reason | EPIC-PLT-01 | S254 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-002.4: the confirmation of a tenant state change shall name the short code to type and say plainly when what was typed does not match (the tenant number is not the short code); the written reason shall be 10 to 500 characters, with the characters left shown while typing, checked on the page and again by the server.

## What changed
- **Confirm field** (offboard): its label names the code, for example "Type the short code to confirm (kesri)". A typed text that does not match shows "Type exactly: kesri. (The tenant number such as TEN-006 is not the short code.)". The button still stays disabled until the code and the reason are right.
- **Reason** (suspend, reactivate, offboard): 10 to 500 characters (was 3 to 300), "N characters left" shown while typing; the admin API refuses anything outside 10 to 500 with HTTP 400. The reason still goes into the audit entry.
- Not changed: the reason fields of parameter requests and approvals (3 to 300).

Files: backend libs/tenants/services/tenant_lifecycle_service.py; frontend src/features/tenants (constants/tenant.constants.ts, components/TenantDetailPage)

Tests: Vitest for the tenant page (counter, mismatch message, 10-character minimum); router test (too short and 501 characters refused, 500 accepted).

## Not in this release
- The reason limits of other screens (parameter requests and approvals).
- Full removal of an offboarded tenant (the purge stays off by default, TENANT_PURGE_ENABLED, PLT-01).

## Open points
- Deployed to the Railway admin API and console (no migration, no device API change).
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (tenant, admin API, API and security backend tests 1523 passed, 3 xfailed; tenant Vitest 172 passed; lint, typecheck and structure checks clean) |
| Regression of this release | Pass |
| Security (S) cases | Pass (the server still checks the short code and the reason; Super Administrator only) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** (17 December 2026) |
