# S106 test summary (2026-12-08)

| Suite | Baseline (closing S105) | Closing S106 |
|---|---|---|
| Backend pytest | 3344 passed | 3344 passed |
| Vitest | 991 | 1016 passed (25 new) |
| Playwright | 180 passed, 2 known failures, 1 skipped | 188 passed, 2 known failures (standard-error.spec.ts), 1 skipped (8 new) |
| PostgreSQL gate | 44 passed | 44 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) - all clean.

Result: no test lost. Go.
