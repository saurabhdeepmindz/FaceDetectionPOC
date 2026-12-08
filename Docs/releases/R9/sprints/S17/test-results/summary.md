# Summary R9 / S17 - EPIC-SEC-01 security baseline: stories 005 to 009 (6 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 957 passed, 2 xfailed; Vitest 14 |
| 2 InvalidRequestException | done, 3 tests |
| 3 MailHeaderService | done, 16 tests |
| 4 SafeText, SafeLink | done, 22 tests (browser case S01 stays with FE-04) |
| 5 escapeCsvCell | done, 11 tests |
| 6 Lint rules | done, 11 tests; script instead of ESLint (see TASKS.md) |
| 7 PayloadTooLarge, InvalidImage | done, 2 tests |
| 8 TenantStatusPolicy | done, 13 tests |
| 9 Closing regression | 991 passed, 2 xfailed, 0 failed; Vitest 58 passed; none lost |

Security gate: static rules (libs, apps) pass, secrets scan pass, structure checks pass (back end and front end), bandit no medium or high finding, dependency audit pass, SBOM pass, front-end lint clean.

Found: DEF-SEC-005 (S3, Open) - the static rules gate fails on four tool scripts in `scripts/` when it runs over the whole back end. It is older than this sprint and is registered, not fixed here.
