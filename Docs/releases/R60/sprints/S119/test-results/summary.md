# S119 test summary (2026-12-08)

| Suite | Baseline (R59 gate) | Closing S119 |
|---|---|---|
| Backend pytest | 3505 passed, 0 skipped, 3 xfailed | 3535 passed, 0 skipped, 3 xfailed (30 new) |
| Vitest | 1148 | see S120 |
| Playwright | 238 passed, 2 known failures, 1 skipped | see S120 |
| PostgreSQL gate | 56 passed | 58 passed (2 new: evaluation tables read-only to the app, tenant isolation) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (30)
The status rule for all eight parameters, the parameter table, source line and age flag, curves and steps, CSV export of each panel, the four routes (roles, no-store, refusals).

Result: no test lost. Go.
