# S55 test results (2026-12-07)

| Item | Baseline (copy of S54 closing) | Closing |
|---|---|---|
| Backend pytest | 2431 passed, 3 xfailed | **2469 passed, 3 skipped, 3 xfailed** |
| Security and static gates | pass | pass (static rules, secrets, structure, bandit) |

Added in S55: 38 passed tests (schema 9, presenter 4, exceptions 3, repository 4, roles 3, step-one value 9, login test pack 6).
The 3 skipped are route cases of the login test pack; they run when `auth_router.login` and `LoginFlowService` arrive in S58 (ST-LGN01-001-BE-01, BE-04).
Not run this sprint: PostgreSQL gate (no migration or database adapter with a new table changed; the repository is tested with a fake session) and the screen tests (no screen card).
