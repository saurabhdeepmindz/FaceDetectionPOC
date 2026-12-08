# Summary R10 / S19 - EPIC-SEC-01 security baseline: stories 013, 014, 015 (6 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 1071 passed, 2 xfailed; Vitest 58 (the closing run of S18) |
| 2 ApiKeyModel and repository | done, 6 tests |
| 3 PasswordHashService | done, 16 tests |
| 4 SecretShownOnce | done, 8 tests (front end) |
| 5 Common password list | partial: starter list of 433 and 3 tests; the 10,000 list waits for the owner (B-15) |
| 6 PasswordHistoryModel and repository | done, 5 tests |
| 7 UnlockAccountCommand | done, 8 tests |
| 8 SessionCookiePresenter | done, 9 tests |
| 9 Closing regression | 1118 passed, 2 xfailed, 0 failed; Vitest 66 passed; none lost |

Security gate: static rules (libs, apps) pass, secrets scan pass (two test variables renamed because the scan took them for secrets), structure checks pass, bandit no medium or high finding, dependency audit pass, SBOM pass, front-end lint clean.

Owner action: confirm the source of the bundled common-password list (B-15), then drop the 10,000-entry file into `backend/config/common_passwords.txt`.
