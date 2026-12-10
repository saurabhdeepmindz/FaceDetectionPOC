# S120 test summary (2026-12-08)

| Suite | Baseline (closing S119) | Closing S120 |
|---|---|---|
| Backend pytest | 3535 passed | 3535 passed |
| Vitest | 1148 | 1155 passed (7 new) |
| Playwright | 238 passed, 2 known failures, 1 skipped | 246 passed, 2 known failures (standard-error.spec.ts), 1 skipped (8 new) |
| PostgreSQL gate | 58 passed | 58 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) - all clean.

Result: no test lost. Go.
