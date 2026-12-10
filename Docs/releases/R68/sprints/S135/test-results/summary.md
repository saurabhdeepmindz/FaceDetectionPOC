# S135 test summary (2026-12-09)

| Suite | Baseline | Closing S135 |
|---|---|---|
| Backend pytest | 3609 passed | 3614 passed, 0 skipped, 3 xfailed |
| Vitest | 1261 | 1267 passed |
| Playwright | 273 passed, 2 known failures, 1 skipped | 275 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 72 passed | 73 passed |

Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
