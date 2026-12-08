# PRD R42 / S83 - Unlock, tenant state and limits (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10): baseline, limits repository, lifecycle service, three tenant routes, unlock service and route, host unlock, composition, whole-stack journey, closing, change list and runbook. Stories: US-LGN01-003 (unlock), US-PLT01-004 (state and limits of a tenant).

## 2. Goals
The named approver unlocks the person behind a reset request (rule L-D3, on the server); a locked Platform Super Administrator is unlocked from the host; a Super Administrator suspends, reactivates or offboards a tenant and sets its two limits; both platform roles read one tenant.

## 3. Decisions applied
- Offboarded is final; an offboard needs the short code typed again; an offboarded tenant's limits are fixed.
- The unlock needs no Idempotency-Key: repeating it changes nothing and is audited once.
- Unlock is separate from approval: unlocking does not approve the reset and sends nothing (a reset does not unlock).
- The way back for the only locked Super Administrator is a command on the host (`scripts/unlock_super_admin.py`), which needs the platform database secret that Deepmindz IT holds; it refuses any other role.
- Limit ranges stay as at creation (1 to 6000 a minute, 1 to 100,000,000 a month); they are parameters for the owner.

## 4. Out of scope
A list of locked accounts that did not ask for a reset, the user lists, the mail provider settings, ending the open sessions of a suspended tenant (the tenant gate already refuses its calls).

## 5. Tests carried forward
All tests of S01 to S82: the closing counts of S82 and the R41 release gate.
