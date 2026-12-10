# EPIC-API-10 Device registry and access - stories built in R65

Version 0.1 - written 9 December 2026 from `Docs/modules/API/DEVICE-ACCESS-DESIGN-v0.1.md`. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Wording marked `[S]` is suggested for ABC to confirm.

| Story | Title | Built in |
|---|---|---|
| US-API10-001 | The device types and what each can do (registry of types) | R65 / S129 |
| US-API10-002 | The profile of a type: photos in a burst, infrared, how it signs in | R65 / S129 |
| US-API10-003 | A Tenant Administrator registers, renames and revokes a device and asks for a new pairing code | R65 / S129, S130 |
| US-API10-004 | A device exchanges its pairing code for its own device key, once | R65 / S129 |
| US-API10-005 | A Viewer reads the list of devices; every change is in the audit log | R65 / S129, S130 |

## Acceptance (short)
- A code is 8 characters without look-alikes, valid 15 minutes, used once; a wrong, used, expired or revoked code gets the same refusal. `[S]`
- Only the hash of a code and of a key is stored; the code and the key are shown once.
- A device of another tenant is not found (404); a platform person cannot use the tenant routes.
- A revoked device cannot be paired or given a code; revoking twice is a conflict.

## Not built yet (R66 onward)
The device key accepted by the device API through the authenticator chain; the device column in the check log; limits per device; last-seen time; the capture agent; client certificates and signed requests.
