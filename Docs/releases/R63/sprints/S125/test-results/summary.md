# S125 test summary (2026-12-09)

| Suite | Baseline | Closing S125 |
|---|---|---|
| Backend pytest | 3575 passed | 3575 passed, 0 skipped, 3 xfailed |
| Vitest | 1156 | 1209 passed |
| Playwright | 246 passed, 2 known failures, 1 skipped | 257 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 62 passed | 63 passed |

New: strictness catalogue tests, the removed direct save, console pages, one PostgreSQL test that a check reads the approved value.
Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
