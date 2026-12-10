# S115 test summary (2026-12-08)

| Suite | Baseline (R57 gate) | Closing S115 |
|---|---|---|
| Backend pytest | 3449 passed, 0 skipped, 3 xfailed | 3470 passed, 0 skipped, 3 xfailed (21 new) |
| Vitest | 1102 | see S116 |
| Playwright | 220 passed, 2 known failures, 1 skipped | see S116 |
| PostgreSQL gate | 50 passed | 51 passed (1 new: the dashboard figures from real rows) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (21)
Totals, outcome mix, refusals by reason, spoofs, percentiles, series steps in IST, window and gate rules, the allowance meter, CSV cells and export limit, roles refused, and the routes.

Result: no test lost. Go.
