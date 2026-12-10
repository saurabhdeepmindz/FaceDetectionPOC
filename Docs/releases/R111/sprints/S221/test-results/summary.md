# S221 test summary (10 December 2026)

| Suite | Result |
|---|---|
| Backend pytest (libs, apps, tests) | 3807 passed, 3 xfailed (end of R113) |
| scripts tests | 229 passed |
| Capture agent tests | 30 passed |
| Structure check | PASS |
| PostgreSQL gate | Not re-run: no database change since R105 (101 passed) |
| Vitest, Playwright | Not re-run: no console change |

This release: scripts suite: 14 backup tests passed; real backup and restore proved on a throwaway PostgreSQL 16.
