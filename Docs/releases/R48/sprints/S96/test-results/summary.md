# S96 test summary (2026-12-08)

| Suite | Baseline (closing S95) | Closing S96 |
|---|---|---|
| Backend pytest | 3172 passed | 3172 passed (no back-end file changed) |
| Vitest | 756 | 828 passed (72 new) |
| Playwright | 144 passed, 2 known failures, 1 skipped | 152 passed, 2 known failures (standard-error.spec.ts), 1 skipped (8 new) |
| PostgreSQL gate | 37 passed | 37 passed |

Gates: lint, structure, typecheck, npm audit (0 vulnerabilities) — all clean.

## Found while building
- The "Activate" button name is contained in "Deactivate"; the browser test uses an exact name.
- A viewer's menu now lists Sites and Groups; the menu test was updated.

Result: no test lost. Go.
