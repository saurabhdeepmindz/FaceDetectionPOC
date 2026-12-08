# S84 test summary (2026-12-08)

| Suite | Baseline (closing S83) | Closing S84 |
|---|---|---|
| Backend pytest | 3074 passed | 3074 passed (no back-end file changed) |
| Vitest | 536 | 594 passed in 84 files (58 new) |
| Playwright | 115 passed, 2 known failures, 1 skipped | 126 passed, 2 known failures (standard-error.spec.ts), 1 skipped (11 new) |
| PostgreSQL gate | 37 passed | 37 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) — all clean.

## Found while running
- The typecheck of the test files caught two test stubs that lacked the new `unlock` call; fixed.
- A first release run under load failed two specs that passed alone (second-factor-setup E03, session-expired E02); the run was repeated with nothing else running (result above).

Result: no test lost. Go.
