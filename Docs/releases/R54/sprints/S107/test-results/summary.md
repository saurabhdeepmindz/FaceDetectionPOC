# S107 test summary (2026-12-08)

| Suite | Baseline (R53 gate) | Closing S107 |
|---|---|---|
| Backend pytest | 3344 passed, 0 skipped, 3 xfailed | 3387 passed, 0 skipped, 3 xfailed (43 new) |
| Vitest | 1016 | see S108 |
| Playwright | 188 passed, 2 known failures, 1 skipped | see S108 |
| PostgreSQL gate | 44 passed | 46 passed (2 new: the platform reads every tenant's outcomes and a refused call adds no check; the device role sees only its own month row and cannot delete it) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (43)
The platform report (default month, a tenant and a period, outcomes that do not add up, tenant people refused, bad months and tenants, the 24-month limit), the CSV (byte order mark, rows and total, audit, formulas made plain text, 10 a minute), the CSV-safe cells, the route (both platform roles, tenant roles keep their own page, 400s, attachment, 429), the call outcome kinds and the counter's kind columns.

## Found while building
- Counters written before this release have no outcome split; a row whose outcomes do not add up is flagged on the page.
- Nothing is counted in production until the device API has its key check and pipelines.

Result: no test lost. Go.
