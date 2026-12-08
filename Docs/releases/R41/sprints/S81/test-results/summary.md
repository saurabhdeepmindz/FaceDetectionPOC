# S81 test summary (2026-12-08)

| Suite | Baseline (R40 gate) | Closing S81 |
|---|---|---|
| Backend pytest | 3034 passed, 0 skipped, 3 xfailed | 3059 passed, 0 skipped, 3 xfailed (25 new) |
| Vitest | 464 | 464 (no screen changed in this sprint) |
| Playwright | 104 passed, 2 known failures, 1 skipped | same |
| PostgreSQL gate | 37 passed | 37 passed (the recovery journey now also reads the approver's list and the tenant list) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) — all pass.

## New tests (25)
For the repository list, the list service, the approver's list route, the tenant list service, the tenant list route and the console page lists (support has no Reset Requests page); the count is the difference of the two full runs.

## Found while running
The tenant list route first used `search` and `page`, the front-end client already sent `q` and `offset`; the route was aligned to the client before anything was built on it. The first draft let support open Reset Requests, because support shares the platform page list; a separate support list now keeps it out.

Result: no test lost. Go.
