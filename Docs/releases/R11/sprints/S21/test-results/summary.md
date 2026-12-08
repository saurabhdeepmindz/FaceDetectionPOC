# Summary R11 / S21 - EPIC-SEC-01 security baseline: stories 005, 006, 007, 008, 009 (7 December 2026)

| Task | Result |
|---|---|
| 1 Baseline | 1200 passed, 2 xfailed; Vitest 88 |
| 2 ValidationErrorService | done, 14 tests; failed request check is now 400 INVALID_REQUEST with fields |
| 3 SchemaNegativeCaseHelper, TestInputValidation, TestListContracts | partial: S01 passes; S02 waits for the list routes (S25) |
| 4 TestInjection, TestLineBreaks | done: S01, S02, S03 pass |
| 5 ScriptStringsSpec | done, 2 Playwright tests |
| 6 ImageCheckService, CheckedImage | done, 61 tests |
| 7 UploadTestSetBuilder, TestImageUpload | done, 48 cases on both apps |
| 8 StatusTransitionPolicy | done, 26 tests |
| 9 TestStatusTransitions | done, S01 passes |
| 10 Closing regression | 1367 passed, 3 xfailed, 0 failed; Vitest 88; Playwright 2; none lost |

Security gate: static rules (libs, apps) pass, secrets scan pass, structure checks pass, bandit no medium or high finding, dependency audit pass, SBOM pass, front-end lint clean.

Expected failures (3): incident-plan walk-through and threat-note review (owner rows), `TC-SEC01-005-S02` (S25).
