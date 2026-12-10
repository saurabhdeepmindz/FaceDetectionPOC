# S113 test summary (2026-12-08)

| Suite | Baseline (R56 gate) | Closing S113 |
|---|---|---|
| Backend pytest | 3425 passed, 0 skipped, 3 xfailed | 3449 passed, 0 skipped, 3 xfailed (24 new) |
| Vitest | 1077 | see S114 |
| Playwright | 211 passed, 2 known failures, 1 skipped | see S114 |
| PostgreSQL gate | 48 passed | 50 passed (2 new: the policy row from real rows) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

## New tests (24)
Defaults and ranges, a saved row read back with who and when, a save inside the ranges with one record for each changed value (old and new), a save that changes nothing, rounding, every out-of-range and not-a-number case refused and recorded, a Viewer, platform people and no tenant refused, a check reading the saved values or the defaults, and the routes.

Result: no test lost. Go.
