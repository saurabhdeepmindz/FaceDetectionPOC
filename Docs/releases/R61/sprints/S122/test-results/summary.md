# S122 test summary (2026-12-08)

| Suite | Baseline (closing S121) | Closing S122 |
|---|---|---|
| Backend pytest | 3536 passed | 3536 passed |
| Vitest | 1155 | 1156 passed (1 new) |
| Playwright | 246 passed, 2 known failures, 1 skipped | 246 passed, 2 known failures (standard-error.spec.ts), 1 skipped (0 new) |
| PostgreSQL gate | 58 passed | 58 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) - all clean.

Result: no test lost. Go.
