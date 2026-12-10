# S128 test summary (2026-12-09)

| Suite | Baseline | Closing S128 |
|---|---|---|
| Backend pytest | 3575 passed | 3575 passed, 0 skipped, 3 xfailed |
| Vitest | 1209 | 1218 passed |
| Playwright | 257 passed, 2 known failures, 1 skipped | 260 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 63 passed | 63 passed |

Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
