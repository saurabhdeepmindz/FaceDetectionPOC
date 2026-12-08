# S56 test results (2026-12-07)

| Item | Baseline (copy of S55 closing) | Closing |
|---|---|---|
| Backend pytest | 2469 passed, 3 skipped, 3 xfailed | **2513 passed, 3 skipped, 3 xfailed** |
| Security and static gates | pass | pass (static rules, secrets, structure, bandit) |

Added in S56: 44 passed tests (code schema 12, return path 15, console routes 3, invalid code 1, session store 5, second-factor 2, accepted code 10; fewer than the sum because some parametrised cases share a test).
The 3 skipped are the route cases of the login test pack (S58). Not run this sprint: screen tests (no screen card); PostgreSQL gate is the release gate task of this sprint (see `releases/R28/test-results/`).
