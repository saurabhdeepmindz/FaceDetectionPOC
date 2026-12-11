# Release R121 - Signed requests for paired devices

Version 0.1 - cut 11 December 2026. Customer: ABC (placeholder). Status: **Closed - Go (11 December 2026)**, code-complete and local; not yet pushed or deployed. Change request: CR-FDAPI-0002 addendum. Built after the owner asked for the epics that do not depend on ABC to be implemented.

## Scope
| Story | Title | Epic | Sprints |
|---|---|---|---|
| US-API10-009 | Signed requests for paired devices | EPIC-API-10 | S239, S240 |

Requirement (FRD addendum v0.12, Suggested until ABC confirms):
- FR-047.1: A paired device shall be able to sign each call to the device API with a secret made for it, instead of sending its key, and a changed, old, repeated or revoked-device call shall be refused with one answer.

## Sprints
| Sprint | Content | Tasks | Status |
|---|---|---|---|
| S239 | Tests first and the building | 3 | **Done 11 December 2026** |
| S240 | Gate and close | 2 | **Done 11 December 2026** |

## What changed
A device that pairs now also gets a **signing secret** (shown once, with its key). The server works the secret out again from the audit key and the device key id (HMAC with a purpose label), so nothing new is stored. A call may carry `X-Device-Key-Id`, `X-Timestamp` and `X-Signature` instead of `X-API-Key`; the signature is HMAC-SHA256 over the time, the method, the path with its query and the SHA-256 of the body. The call is refused with the same 401 when the signature is wrong, the time is more than five minutes away, the same signature was already used, or the device is revoked or not yet paired. A signed call has the same scope as a key call (recognise only; an enrol route gives 403) and a refusal is written to the security log and audit like a wrong key. The key path is unchanged. The capture agent keeps the signing secret next to the key and then signs every call (it sends the key id, never the key).

Files: libs/devices/services/device_signing_service.py, device_pairing_service.py, apps/recognition_api/dependencies/api_key_dependency.py, runtime/real_guards.py, apps/admin_api/composition/devices_composition.py, capture-agent fdapi_agent/api_client.py and cli.py

Tests: 12 service tests, 4 route-guard tests, 1 capture agent test (TC-API10-009-P01, P02, S01..S05, F01, J01..J04)

## Not in this release
- **Client certificate (mutual TLS):** not built. The certificate is checked by the reverse proxy, not by the application, and the Railway setup has no such proxy; it needs the customer's network design (OI-002). The credential list in `DEVICE-ACCESS-DESIGN-v0.1.md` still shows it as later.
- A repeated signed call is remembered inside one server process only. With more than one device API server, the single-use challenge still stops a copied check (see `Docs/runbook/SCALE-OUT.md`).

## Open points
- Migration 0037 (R122) passed the PostgreSQL 16 gate on 11 December 2026 (migrations up, down, up; 101 tests, including the tenant purge with group_gate_limits). Nothing of R121 to R123 is pushed or deployed yet; the admin API needs migration 0037 on Railway before R122 works there.
- **Epics still pending:** `Docs/releases/planned/PENDING-EPICS.md`, `Docs/Pipeline/PIPELINE-STATUS.html`.

## Regression gate
| Item | Result |
|---|---|
| Regression of all earlier releases | Pass (backend 4207 passed, 3 xfailed (libs, apps, tests, scripts); capture agent 43 passed; structure check pass) |
| PostgreSQL 16 run | Pass on 11 December 2026 (101 passed; migration 0037 up, down, up) |
| Regression of this release | Pass (see Tests above) |
| Security (S) cases | Pass (structure and security suites clean; route inventory has no open route) |
| Open S1 / S2 defects | 0 |
| Go / no-go | **Go** for local use (11 December 2026) |
