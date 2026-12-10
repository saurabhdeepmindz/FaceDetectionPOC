# S117 test summary (2026-12-08)

| Suite | Baseline (R58 gate) | Closing S117 |
|---|---|---|
| Backend pytest | 3470 passed, 0 skipped, 3 xfailed | 3505 passed, 0 skipped, 3 xfailed (35 new) |
| Vitest | 1130 | see S118 |
| Playwright | 230 passed, 2 known failures, 1 skipped | see S118 |
| PostgreSQL gate | 51 passed | 56 passed (5 new: the dashboard figures from real rows) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (35)
Removing a platform account (kept, hidden from every read, sessions ended), the last-Super-Administrator rule, resetting a second factor, the action log read (names shortened, period, paging, Super Administrator only), and the read-only list for Support.

Result: no test lost. Go.
