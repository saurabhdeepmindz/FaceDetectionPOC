# FaceDetectAPI conformance pack

Version 0.1 - 10 December 2026 (R92). For ABC's integration team and for our own acceptance run.

## What it is
A command that checks a running device API against the published contract (`Docs/integration/INTEGRATION-GUIDE.md`, `Docs/openapi/recognition-api.json`). It needs **no photo** and changes no data. It says PASS or FAIL for each promise and exits with code 0 only when all pass.

## What it checks (12 checks)
| # | Check | The promise |
|---|---|---|
| 1 | Liveness route | `GET /health/live` answers 200 `{status: live}` |
| 2 | Readiness route | `GET /health/ready` answers 200, or 503 in the standard error body |
| 3 | No key | 401 in the standard envelope `{request_id, outcome, data, error}` |
| 4 | Wrong key | 401 |
| 5 | Body that is not JSON | 400 |
| 6 | A tenant named in the body | refused (400): the tenant is the key's, never the caller's |
| 7 | Unknown route | standard 404 |
| 8 | Reply headers and the terminal result block | security headers and request id present; a 200 verify reply carries `data.result` with a decision, a message and, for a non-match, a reason; no attendance, shift or late field anywhere |
| 9 | Rate limit headers | `X-RateLimit-Limit` and `X-RateLimit-Remaining` on an authenticated reply |
| 10 | Erasing needs its own key scope | with a normal key, `DELETE /v1/faces/{id}` is 403 (or 404 for an unknown person) |
| 11 | Metrics closed to the public | `GET /metrics` is 403 or 404 |
| 12 | Live documentation page closed | `GET /docs` is 403 or 404 in production |

## How to run it
```
cd source-code/backend
set FDAPI_CONFORMANCE_KEY=<a key of the tenant being checked, with the recognise scope>
python -m scripts.conformance_check https://<device api address> [group id]
```
- Use a **normal terminal key** (enrol and/or recognise). Do **not** use a key that has the erase scope: check 10 expects it to be refused.
- The address must be https. The key is read from the environment and is never printed or written.
- Check 8 sends two tiny placeholder frames; a real deployment answers 400 or 422 with a photo refusal code, which is also accepted (the envelope is checked instead). A real photo run (accuracy, spoof) is a separate acceptance step and needs ABC photos.
- A key without the recognise scope, an exhausted allowance or a suspended tenant will show as a FAIL or a different status in check 8; the detail column says which.

- **The Railway test service shows check 12 as FAIL on purpose:** it runs in the development profile with the documentation page switched on so the team can read it. The production service must show PASS.

## Result
The command prints a table (PASS or FAIL with a reason) and the count passed. Keep it with the acceptance records.

## How the pack stays true
`scripts/test_conformance_check.py` runs the same checks against the real application in the test suite on every release, and shows that a broken reply (a plain error body, an attendance field, an open metrics route, a non-match without a reason) fails the matching check.

## Not in the pack
- Accuracy and spoof detection on ABC photos (needs the photos).
- Load and speed (EPIC-API-09).
- The signed webhook (waits for ABC's decision, Q-009).
