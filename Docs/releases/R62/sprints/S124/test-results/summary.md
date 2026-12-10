# S124 test summary (2026-12-08)

| Suite | Baseline | Closing S124 |
|---|---|---|
| Backend pytest | 3575 passed | 3575 passed, 0 skipped, 3 xfailed |
| Vitest | 1156 | 1156 passed |
| Playwright | 246 passed, 2 known failures, 1 skipped | 246 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 62 passed | 62 passed |

No front-end change; counts unchanged.
Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
