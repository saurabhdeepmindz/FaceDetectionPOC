# S208 test summary (10 December 2026)

| Suite | Closing |
|---|---|
| Backend pytest (libs, apps, tests) | 3745 passed, 3 xfailed (the full suite was run once, at the end of the batch R103 to R106, and the new tests of each release were run when it was built) |
| scripts tests | 200 passed |
| PostgreSQL gate | 101 passed (`scripts/db/run_pg_gate.sh`, throwaway container) |
| Vitest, Playwright | Not re-run (no console change) |

Note: the R102 figure of 3908 was counted over a different set of folders, so the two numbers are not compared; no test file was removed.
