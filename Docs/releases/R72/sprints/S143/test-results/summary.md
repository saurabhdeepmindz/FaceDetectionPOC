# S143 test summary (2026-12-09)

| Suite | Baseline | Closing S143 |
|---|---|---|
| Backend pytest | 3647 passed | 3671 passed, 0 skipped, 3 xfailed |
| Vitest | 1271 | 1282 passed |
| Playwright | 276 passed, 2 known failures, 1 skipped | 278 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 76 passed | 77 passed |

Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
