# EPIC-API-10 Device registry and access - stories built in R66

Version 0.1 - written 9 December 2026 from `Docs/modules/API/DEVICE-ACCESS-DESIGN-v0.1.md`. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Wording marked `[S]` is suggested for ABC to confirm.

| Story | Title | Built in |
|---|---|---|
| US-API10-006 | A paired device key is accepted by the device API; the device is marked seen; the Devices page shows when | R66 / S131, S132 |
| US-API10-007 | The check log names the device of a call; revoking a device stops its key at once | R66 / S131, S132 |

## Acceptance (short)
- The device key goes in `X-API-Key`; a wrong secret, an unknown id, a waiting device and a revoked device all get the same 401 as a wrong API key.
- A device key may recognise only; a call that needs another permission is refused with 403.
- A revoked device is refused at once: its cached key is removed in the same step, and if the cache cannot be reached the audit entry says so and the entry ends within a minute.
- Another tenant's device name never appears in a tenant's check log.

## Not built yet
A limit value set per device in the console; the capture agent for the USB camera; client certificates and signed requests; the device in the CSV export; a filter by device in the Audit Log Viewer.
