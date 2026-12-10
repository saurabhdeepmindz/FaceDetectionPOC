# S111 test summary (2026-12-08)

| Suite | Baseline (R55 gate) | Closing S111 |
|---|---|---|
| Backend pytest | 3398 passed, 0 skipped, 3 xfailed | 3425 passed, 0 skipped, 3 xfailed (27 new) |
| Vitest | 1042 | see S112 |
| Playwright | 203 passed, 2 known failures, 1 skipped | see S112 |
| PostgreSQL gate | 47 passed | 48 passed (1 new: the audit log from real rows) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (27)
Default window, filters, pages by cursor without a gap or repeat, empty and later-empty page, bad filters (400, nothing read), platform people (403), detail and the one 404, the CSV (BOM, IST, safe cells, audited), the 31-day and row limits, the 10-a-minute limit, and the routes.

Result: no test lost. Go.
