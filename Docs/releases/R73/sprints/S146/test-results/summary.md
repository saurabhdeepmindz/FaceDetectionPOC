# S146 test summary (2026-12-09)

| Suite | Baseline | Closing S146 |
|---|---|---|
| Backend pytest | 3671 passed | 3694 passed, 0 skipped, 3 xfailed |
| Vitest | 1282 | 1286 passed |
| Playwright | 278 passed, 2 known failures, 1 skipped | 279 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 77 passed | 78 passed |

Gates: static rules, secrets scan, structure, bandit, ruff, lint, typecheck, npm audit - see gates.txt.

Result: no test lost. Go.
