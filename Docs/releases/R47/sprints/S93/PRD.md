# PRD R47 / S93 - API keys console (back end)

Version 0.1 - cut 8 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-08)**.

## 1. Overview
10 tasks (limit 10). Stories: US-TEN05-001, US-TEN05-002, US-TEN05-003.

## 2. Goals
A tenant Administrator lists, makes and revokes the keys of their own tenant from the console. The device side already checked keys; only the console routes were missing.

## 3. Decisions applied
- Only a tenant Administrator of a tenant may do it. A viewer, a platform person and anyone without a tenant get 403. The tenant is taken from the session, never from the request.
- The whole key is in the create answer only (`Cache-Control: no-store`). The database keeps the key id and a SHA-256 hash; the list never holds a key or a hash. The audit holds ids only.
- A key may carry the scopes enrol and recognise.
- A key of another tenant and an unknown key give the same 403, so a key id cannot be probed.
- A revoke is final; a second revoke is 409. The key leaves the cache at once; a device node that holds it stops accepting it within the cache time (60 seconds).
- The console uses the platform pool, so migration 0019 grants it INSERT and UPDATE on `api_keys` (no DELETE).

## 4. Out of scope
A requests-a-minute figure per key (TEN05-008; there is no such column yet), a key's use count, rotation.

## 5. Tests carried forward
All tests of S01 to S92: the closing counts of S92 and the R46 release gate.
