# S114 test summary (2026-12-08)

| Suite | Baseline (closing S113) | Closing S114 |
|---|---|---|
| Backend pytest | 3449 passed | 3449 passed |
| Vitest | 1077 | 1102 passed (25 new) |
| Playwright | 211 passed, 2 known failures, 1 skipped | 220 passed, 2 known failures (standard-error.spec.ts), 1 skipped (9 new) |
| PostgreSQL gate | 50 passed | 50 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) - all clean.

Result: no test lost. Go.
