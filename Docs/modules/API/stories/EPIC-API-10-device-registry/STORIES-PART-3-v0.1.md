# EPIC-API-10 Device registry and access - story built in R67

Version 0.1 - written 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Wording marked `[S]` is suggested for ABC to confirm.

| Story | Title | Built in |
|---|---|---|
| US-API10-008 | A request limit per device, set by the Tenant Administrator | R67 / S133, S134 |

## Acceptance (short)
- The Tenant Administrator gives a device a limit of 1 to 100000 requests a minute, or removes it; a Viewer and a platform person are refused (403); a device of another tenant is 404; a revoked device cannot be changed (409).
- The device API counts each device on its own and applies the lower of the device limit and the tenant limit; a device limit never raises the tenant limit.
- A change reaches the device API within a minute; each change is written to the audit log with the old and the new value.

## Not built yet
The capture agent for the USB camera; client certificates and signed requests; the device in the CSV export; a filter by device in the Audit Log Viewer.
