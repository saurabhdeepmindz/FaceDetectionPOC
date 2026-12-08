# S75 test summary (2026-12-07)

| Suite | Baseline (closing S74) | Closing S75 |
|---|---|---|
| Backend pytest | 2921 passed, 2 skipped, 3 xfailed | 2935 passed, 2 skipped, 3 xfailed |
| Vitest | 376 | 376 (frontend unchanged) |
| Playwright | 78 passed, 2 known failures, 1 skipped | same (frontend unchanged) |
| PostgreSQL gate | 31 passed | 35 passed (4 new: per-call repository 2, credential journey 2) |

Gates: static rules, secrets scan, structure, bandit — all pass.

What the journey test proved on PostgreSQL 16: an invited person opens the mailed link, sets a password, registers the app, is signed in (access cookie) and `GET /me` gives the role; the same link is then refused.

Findings on the way (fixed): the composition needed doors for the session-authentication service and two repositories; the real app refuses a call with a cookie and no console header (the browser client already sends it).

Result: no test lost. Go.
