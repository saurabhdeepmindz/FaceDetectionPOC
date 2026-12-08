# PRD R52 / S103 - Limits and capabilities take effect (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-PLT02-001, 003, 004, 005, 006, 007, 008 (EPIC-PLT-02). Before this release the limits were stored and editable (R42) but nothing read them.

## 2. Goals
The limits and capability switches that a Super Administrator saves are what the device API enforces from the next request, and the platform can read the allowance used and warn at 80 per cent.

## 3. Decisions applied
- **"Applied at once" = read on every request, no cache** (TBD-PLT02-15 left the time open). The device API reads the tenant's saved row on each call, as it already reads the tenant's state. Cost: one small database read per call (two when the allowance is enforced). A short cache is a later option if load shows it is needed. A failed or empty read is 503, never "no limit" (fails closed).
- **Request limit:** the tenant's saved limit replaces the platform default of 600 a minute for that tenant's keys; headers show that limit; another tenant is never counted. A key's own lower limit is not built (keys have no limit field). Without a database the platform default stays.
- **Reply codes:** kept `RATE_LIMITED` (Annex D.5) for the 429 of the request limit (the story says RATE_LIMIT_EXCEEDED; TBD-PLT02-01 stays open); new `ALLOWANCE_EXCEEDED` (429) and `FEATURE_NOT_ENABLED` (403).
- **Monthly allowance (stop or warn only is the owner's question, TBD-PLT02-03):** built behind the setting `ENFORCE_MONTHLY_ALLOWANCE`, **off by default**. Only verify and identify are checked, as CD-17 counts only those. With the setting off nothing is read.
- **Capabilities:** both start **off** ("a tenant gets only what it bought"). The standalone live-person route needs `standalone_liveness`; any call that carries an infrared picture (live-person or enrolment) needs `infrared`. The tenant always comes from the key; a flag in the body is ignored. The full list of switches and their defaults is open (TBD-PLT02-06).
- **Switches are saved on their own call** (`PUT /admin/v1/tenants/{id}/features`), not in one unit with the limits; every real change is audited with old and new values; a change that changes nothing writes no entry; an offboarded tenant is 409.
- **Warning at 80 per cent (TBD-PLT02-05, channel open):** `AllowanceWarningService` raises one flag a month per active tenant when checks used reach 80 per cent of the allowance (whole-number maths) and writes an audit entry holding only that tenant's figures. It runs hourly beside the admin API; a repeat pass is harmless. No e-mail is sent (no provider, channel undecided); the figures and the flag are shown on the tenant page.
- Role: both platform roles read the switches and the allowance; only the Super Administrator changes.

## 4. Found while building
- **Nothing here is reachable in production yet:** the device API's real wiring still has no key check and no pipelines (listed as gaps), so no call arrives and no check is counted. It is proved with route tests that use stand-ins and, for the reader, the switch store and the warning, on PostgreSQL 16 with the real store and the real roles.
- The checks-used count only grows once the pipelines run and count (`usage_counter`); until then the warning never fires in real life.
- The challenge route and the frame inspection of the live-person flow are not gated by the standalone switch; ABC should say what the capability covers.
- Two names for the same 429 (RATE_LIMITED and RATE_LIMIT_EXCEEDED).

## 5. Out of scope
The stale-save version check of the limits (last save wins), the "Close to their allowance" list of the Platform Overview (PLT-03), the tenant dashboard warning (TEN-01), an e-mail to the tenant administrators, a key's own lower limit, caching.

## 6. Tests carried forward
All tests of S01 to S102.
