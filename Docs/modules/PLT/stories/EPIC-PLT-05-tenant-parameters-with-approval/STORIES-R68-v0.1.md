# EPIC-PLT-05 Tenant parameters with approval - story built in R68

Version 0.1 - written 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Wording marked `[S]` is suggested for ABC to confirm.

| Story | Title | Built in |
|---|---|---|
| US-PLT05-009 | The person who asked sees the decision on a request until they dismiss it; the platform picks a tenant by name on the Parameter History | R68 / S135, S136 |

## Acceptance (short)
- After a request is approved, rejected or expired, the person who asked sees a notice on Parameters with the decision, the time, who decided and the note; it stays until they press Got it.
- A colleague, a Viewer and a platform person do not see it; a platform person gets 403 on the dismiss route.
- Decisions made before R68 do not appear as new.
- A note with markup is shown as text.
- The platform Parameter History offers the tenants by name; if the list cannot be read the typed id is offered.
