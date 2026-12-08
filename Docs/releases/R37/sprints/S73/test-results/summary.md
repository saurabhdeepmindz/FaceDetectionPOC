# S73 test summary (2026-12-07)

| Suite | Baseline (closing S72) | Closing S73 |
|---|---|---|
| Backend pytest | 2894 passed, 2 skipped, 3 xfailed | 2918 passed, 2 skipped, 3 xfailed |
| Vitest | 360 | 360 (frontend unchanged) |
| Playwright | 69 passed, 2 known failures, 1 skipped | same (frontend unchanged) |
| PostgreSQL gate | 23 passed | 29 passed (6 new: tenant onboarding records, link purposes, grants) |

Gates: static rules (libs, apps, scripts), secrets scan, structure check, bandit — all pass.

New in this sprint: migration 0016 (tenant onboarding columns, tenant_limits, widened link purposes, grants for the app and platform roles, display-number sequence), link purposes `mfa_reset` and `both`, `no-store` on error replies of `/admin/v1/auth/*`, and the `InvitationLinkDatabaseRepository` export.

Finding on the way: row security applies to `admin_users` (tenant-scoped); the PG test asserts the app role reads the other account tables and sees no platform user without a tenant bound.

Result: no test lost; 24 backend tests and 6 PG tests added. Go.
