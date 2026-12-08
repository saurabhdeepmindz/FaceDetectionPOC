# S58 test results (2026-12-07)

| Item | Baseline (copy of S57 closing) | Closing |
|---|---|---|
| Backend pytest | 2554 passed, 8 skipped, 3 xfailed | **2614 passed, 2 skipped, 3 xfailed** |
| Security and static gates | pass | pass (static rules, secrets, structure, lock files, dependency audit, bandit) |
| PostgreSQL 16 (release gate) | - | 23 passed in 74 s |

Built: AuditFieldFilter, AuthAuditService, FailedAttemptService, LoginFlowService, CodeStepService, the auth routes (`/admin/v1/auth/login`, `/admin/v1/auth/code`), the failed administrator sign-in alert rule, AuthAuditService counter feed, test kit `tests/api/auth_app_kit.py`.
The 6 route cases skipped in S57/S58 planning (login 3, code step 3) now run. The 2 still skipped are the refresh and logout route cases (US-LGN01-004 route cards, not in R29).
Notes: the existing overall alert FailedSignInsHigh stays; the new rule adds the administrator-only threshold (10 in 5 minutes, Suggested). Ending an earlier session at sign-in needs the session guard (later card); `previous_session_id` is already supported. Unlock by an administrator (rule L-D3) is a later sprint of US-LGN01-003.
