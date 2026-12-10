# PRD R66 / S131 - The device key on the device API

Version 0.1 - cut 9 December 2026. Customer: ABC (placeholder). Product: FaceDetectAPI (FDAPI). Status: **Done (2026-12-09)**.

## 1. Overview
7 tasks (limit 10). Stories: US-API10-006, US-API10-007 (server part). Second part of EPIC-API-10.

## 2. Goals
A paired device sends its own key in the same header as an API key (`X-API-Key`) and is accepted; the check log names the device; revoking stops it at once.

## 3. Decisions applied (recommended, to confirm)
- A device key may only recognise (verify, identify, liveness, challenge, inspect). Enrolling stays with API keys and the console.
- The device key id starts with `fdd_`, so the two kinds of key never mix.
- The tenant is not known before the key is read; two narrow database policies allow exactly one row, the one the server declared for that transaction.
- Per-device limits: the request limit already counts each key on its own, so each device has its own bucket. A separate limit value per device is not built.
- The last-seen time is set on every key check that reaches the database (at most once a minute for a key, because the key is cached for up to 60 seconds).

## 4. Out of scope
Limits set per device in the console; the capture agent; client certificates and signed requests; the device in the CSV export of the log.

## 5. Tests carried forward
All tests of S01 to S130.
