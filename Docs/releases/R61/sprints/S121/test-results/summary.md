# S121 test summary (2026-12-08)

| Suite | Baseline (R60 gate) | Closing S121 |
|---|---|---|
| Backend pytest | 3535 passed, 0 skipped, 3 xfailed | 3536 passed, 0 skipped, 3 xfailed (1 new) |
| Vitest | 1155 | see S122 |
| Playwright | 246 passed, 2 known failures, 1 skipped | see S122 |
| PostgreSQL gate | 58 passed | 58 passed (the audit row now holds the reason) |

Gates: static rules (libs, apps, scripts), secrets scan, structure, bandit (0 issues of medium or higher), ruff (I, F) - all pass.

Result: no test lost. Go.
