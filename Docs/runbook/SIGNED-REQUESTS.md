# Signed requests: how a paired device signs a call

Version 0.1 - written 11 December 2026 (release R121). Audience: whoever writes the software on a terminal. The capture agent already does this.

## What the device receives at pairing
`POST /admin/v1/devices/pair` answers once with `device_key` (as before), `device_id`, `name`, `type`, `profile` and now `signing_secret` (64 hex characters). Keep both in the device's credential store; neither is shown again. A device paired before R121 has no signing secret and keeps using its key; to sign, pair it again.

## What the device sends
Instead of `X-API-Key`:

| Header | Value |
|---|---|
| `X-Device-Key-Id` | the part of the device key before the dot, e.g. `fdd_abc...` |
| `X-Timestamp` | the time in whole seconds since 1970 (the device clock must be within 5 minutes of the server) |
| `X-Signature` | lowercase hex of HMAC-SHA256, key = `signing_secret` (as text), message = the four lines below |

Message (joined with a line feed, no trailing one):
```
<X-Timestamp>
<METHOD in capitals>
<path with the query, as sent, e.g. /v1/faces/identify>
<lowercase hex SHA-256 of the exact body bytes; of nothing when there is no body>
```

## Answers
One 401 for every reason: wrong signature, a changed body, path or method, a time more than 5 minutes away, the same signature sent twice, an unknown, revoked or not-yet-paired device. A signed call has the same scope as the key (recognise only; a route that needs enrol gives 403). A refusal is written to the security log and the audit like a wrong key.

## Notes
- The secret is worked out by the server from the audit key and the key id, so rotating the audit key makes every signing secret change (devices pair again).
- Revoking a device in the console stops its signed calls at once (the device status is read on each call).
- The client certificate (mutual TLS) credential is not built: it is checked by the reverse proxy; see the release notes of R121.
