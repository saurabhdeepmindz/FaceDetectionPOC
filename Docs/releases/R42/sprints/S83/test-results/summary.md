# S83 test summary (2026-12-08)

| Suite | Baseline (R41 gate) | Closing S83 |
|---|---|---|
| Backend pytest | 3059 passed, 0 skipped, 3 xfailed | 3074 passed, 0 skipped, 3 xfailed (15 new) |
| Vitest | 536 | 536 (no screen changed in this sprint) |
| Playwright | 115 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the recovery journey now also covers the tenant state, the limits and both unlocks) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (15)
Tenant detail, status and limits routes (9), unlock route (4), host unlock (2); the count is the difference of the two full runs.

## Found while running
- The new request schemas first built on the plain base class; the standing schema test (every request schema extends the strict base) caught it.
- On PostgreSQL, a locked person's own session is refused (401), so they cannot unlock themselves; the journey expects 401, not 403.

Result: no test lost. Go.
