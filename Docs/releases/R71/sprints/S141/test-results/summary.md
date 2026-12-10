# S141 test summary (2026-12-09)

| Suite | Baseline | Closing S141 |
|---|---|---|
| Backend pytest | 3643 passed | 3647 passed, 0 skipped, 3 xfailed |
| Vitest | 1267 | 1271 passed |
| Playwright | 275 passed, 2 known failures, 1 skipped | 276 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 73 passed | 76 passed |

Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
