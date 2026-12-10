# PRD R72 / S143 - Keep period per tenant

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
5 tasks (limit 10). Story: US-PLT01-014 (per-tenant keep period).

## 2. Goals
The platform sets how many months the usage records of an offboarded tenant are kept, per tenant (owner decision of 9 December 2026: 12 months by default, configurable per tenant).

## 3. Decisions applied (confirmed by the owner)
- Only a Super Administrator changes it; each change is audited with the new value.
- Default 12, range 1 to 120 months; offboarding uses the tenant's own value; changing it after offboarding moves the keep date.
- Removal of an Administrator is a soft delete (account kept inactive); a tenant always keeps at least one active Administrator.

## 4. Out of scope
The deletion job. The owner's rule is: storage (photos, face data) is deleted at offboarding and all other data stays inactive for the record, so the customer can come back. That job belongs to the privacy epic (EPIC-API-07) and is not built here.

## 5. Tests carried forward
All tests of S01 to S142.
