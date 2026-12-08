# S57 test results (2026-12-07)

| Item | Baseline (copy of S56 closing) | Closing |
|---|---|---|
| Backend pytest | 2513 passed, 3 skipped, 3 xfailed | **2554 passed, 8 skipped, 3 xfailed** |
| Security and static gates | pass | pass (static rules, secrets, structure, lock files, dependency audit, bandit) |

Added in S57: 41 passing tests (session issue 5, auth settings 11, cookie util 8, auth event 2, forbidden unlock 2, code-step pack 8, refresh/logout pack 5) and 5 skipped route cases (3 code step: owner S58; 2 refresh/logout: route cards of US-LGN01-004).
Found and fixed: the code schema trimmed spaces, so " 123456" was accepted (now refused); cookie setting stays only in the presenter (a test guards it).
Not run this sprint: screen tests (no screen card); PostgreSQL gate belongs to the release gate (S58).
