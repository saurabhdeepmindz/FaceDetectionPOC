# S139 test summary (2026-12-09)

| Suite | Baseline | Closing S139 |
|---|---|---|
| Backend pytest | 3629 passed | 3643 passed, 0 skipped, 3 xfailed |
| Vitest | 1267 | 1267 passed |
| Playwright | 275 passed, 2 known failures, 1 skipped | 275 passed, 2 known failures (standard-error.spec.ts), 1 skipped |
| PostgreSQL gate | 73 passed | 73 passed |
| Production-profile Docker run | none | pass (`production-smoke.txt`) |

Gates: static rules, secrets scan, structure, bandit (0), ruff, lint, typecheck, npm audit (0) - all clean.

Result: no test lost. Go.
