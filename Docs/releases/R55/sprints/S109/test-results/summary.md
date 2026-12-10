# S109 test summary (2026-12-08)

| Suite | Baseline (R54 gate) | Closing S109 |
|---|---|---|
| Backend pytest | 3387 passed, 0 skipped, 3 xfailed | 3398 passed, 0 skipped, 3 xfailed (11 new) |
| Vitest | 1032 | see S110 |
| Playwright | 196 passed, 2 known failures, 1 skipped | see S110 |
| PostgreSQL gate | 46 passed | 47 passed (1 new: the overview from real rows) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (11)
Counts by state, checks and the busiest with their share (at most 5, none with no checks), close to the allowance (80 per cent edge, highest first, no allowance or not active left out), no tenants, tenant people refused, overview and report agree, and the route (both platform roles, 401, 403, no-store).

Result: no test lost. Go.
