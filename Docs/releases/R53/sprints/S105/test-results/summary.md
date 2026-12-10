# S105 test summary (2026-12-08)

| Suite | Baseline (R52 gate) | Closing S105 |
|---|---|---|
| Backend pytest | 3300 passed, 0 skipped, 3 xfailed | 3344 passed, 0 skipped, 3 xfailed (44 new) |
| Vitest | 991 | see S106 |
| Playwright | 180 passed, 2 known failures, 1 skipped | see S106 |
| PostgreSQL gate | 41 passed | 44 passed (3 new: a counted check writes month and day and an uncounted call nothing; a tenant reads only its own days; the device role cannot delete a day) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (44)
IST day rules, which calls count (CD-17), the usage report (default month, quiet days, 80 per cent and used-up flags, empty, past month, tenant from the session, platform person refused, bad months) and the CSV (equals the page, audited, bad periods, oldest kept day, 10 a minute), the two routes, and the updated counter tests.

## Found while building
- The counter was never switched on before; it is now.
- Nothing is counted in production until the device API has its key check and pipelines.

Result: no test lost. Go.
