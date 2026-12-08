# S86 test summary (2026-12-08)

| Suite | Baseline (closing S85) | Closing S86 |
|---|---|---|
| Backend pytest | 3084 passed | 3084 passed (no back-end file changed) |
| Vitest | 594 | 634 passed (40 new) |
| Playwright | 126 passed, 2 known failures, 1 skipped | 131 passed, 2 known failures (standard-error.spec.ts), 1 skipped (5 new) |
| PostgreSQL gate | 37 passed | 37 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) — all clean.

Result: no test lost. Go.
