# S134 test summary (2026-12-09)

| Suite | Baseline | Closing S134 |
|---|---|---|
| Backend pytest | 3597 passed | 3609 passed, 0 skipped, 3 xfailed |
| Vitest | 1234 | 1261 passed |
| Playwright | 265 passed, 2 known failures, 1 skipped | 273 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 69 passed | 72 passed |

Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
