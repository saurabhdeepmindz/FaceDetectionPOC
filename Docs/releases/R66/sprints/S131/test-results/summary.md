# S131 test summary (2026-12-09)

| Suite | Baseline | Closing S131 |
|---|---|---|
| Backend pytest | 3593 passed | 3597 passed, 0 skipped, 3 xfailed |
| Vitest | 1231 | 1234 passed |
| Playwright | 264 passed, 2 known failures, 1 skipped | 265 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 67 passed | 69 passed |

Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
